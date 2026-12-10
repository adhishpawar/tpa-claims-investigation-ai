"""Validate client-inputs config files (standard library only).

Usage:  python -I validate_config.py [config_dir]
Default config_dir: ./config-templates next to this script.
Checks each <name>.sample.json (or <name>.json if the client supplies a final file)
for required keys, types, enum values, ID uniqueness and cross-references.
Exit code 0 = all pass, 1 = errors found.
"""
import json
import os
import re
import sys

ROLES = {"R-CPE", "R-CA", "R-MR", "R-CIO", "R-SCM", "R-ADM", "R-AUD"}
NAMES = ["document_types", "document_checklists", "extraction_fields", "consistency_checks",
         "policy_clause_categories", "report_templates", "roles_permissions", "case_statuses"]


class Ctx:
    def __init__(self):
        self.errors = []

    def err(self, where, msg):
        self.errors.append(f"{where}: {msg}")

    def need(self, obj, keys, where):
        ok = True
        for k, t in keys.items():
            if k not in obj:
                self.err(where, f"missing key '{k}'")
                ok = False
            elif t is not None and not isinstance(obj[k], t):
                self.err(where, f"key '{k}' should be {t}")
                ok = False
        return ok

    def enum(self, val, allowed, where):
        if val not in allowed:
            self.err(where, f"value {val!r} not in {sorted(map(str, allowed))}")

    def pattern(self, val, pat, where):
        if not isinstance(val, str) or not re.fullmatch(pat, val):
            self.err(where, f"{val!r} does not match {pat}")

    def unique(self, items, key, where):
        seen = set()
        for x in items:
            v = x.get(key)
            if v in seen:
                self.err(where, f"duplicate {key} {v!r}")
            seen.add(v)
        return seen


def header(c, d, name):
    c.need(d, {"config_id": str, "version": str, "_illustrative": bool}, name)
    if d.get("config_id") != name:
        c.err(name, f"config_id should be '{name}'")


def items(c, d, key, name):
    v = d.get(key)
    if not isinstance(v, list) or not v:
        c.err(name, f"'{key}' must be a non-empty list")
        return []
    return [x for x in v if isinstance(x, dict)]


def v_document_types(c, d, reg):
    n = "document_types"
    dts = items(c, d, "document_types", n)
    for x in dts:
        w = f"{n}/{x.get('id')}"
        c.need(x, {"id": str, "name": str, "group_id": str, "contains_personal_data": bool}, w)
        c.pattern(x.get("id"), r"DT-[A-Z0-9-]+", w)
        c.pattern(x.get("group_id"), r"G[1-9]", w)
    reg["dt"] = c.unique(dts, "id", n)


def v_document_checklists(c, d, reg):
    n = "document_checklists"
    cls = items(c, d, "checklists", n)
    c.unique(cls, "id", n)
    combos = set()
    for x in cls:
        w = f"{n}/{x.get('id')}"
        c.need(x, {"id": str, "claim_type": str, "claim_sub_type": str, "insurer": str, "items": list}, w)
        c.pattern(x.get("id"), r"CL-[A-Z0-9-]+", w)
        c.enum(x.get("claim_type"), {"cashless", "reimbursement", "any"}, w)
        combo = (x.get("claim_type"), x.get("claim_sub_type"), x.get("insurer"))
        if combo in combos:
            c.err(w, f"two checklists for the same claim type/sub-type/insurer {combo}")
        combos.add(combo)
        c.unique(x.get("items", []), "document_type_id", w)
        for it in x.get("items", []):
            iw = f"{w}/{it.get('document_type_id')}"
            c.need(it, {"document_type_id": str, "requirement": str}, iw)
            if it.get("document_type_id") not in reg.get("dt", set()):
                c.err(iw, "document_type_id not defined in document_types")
            c.enum(it.get("requirement"), {"mandatory", "conditional", "optional"}, iw)
            if it.get("requirement") == "conditional" and not it.get("condition"):
                c.err(iw, "conditional item needs 'condition'")
            for r in it.get("waivable_by", []):
                c.enum(r, ROLES, iw)


DTYPES = {"string", "date", "datetime", "integer", "decimal", "currency_inr", "boolean", "enum", "table"}


def v_extraction_fields(c, d, reg):
    n = "extraction_fields"
    fls = items(c, d, "field_lists", n)
    c.unique(fls, "document_type_id", n)
    allf = set()
    for fl in fls:
        w = f"{n}/{fl.get('document_type_id')}"
        if fl.get("document_type_id") not in reg.get("dt", set()):
            c.err(w, "document_type_id not defined in document_types")
        fields = fl.get("fields") or []
        if not fields:
            c.err(w, "fields must be non-empty")
        c.unique(fields, "field_id", w)
        for f in fields:
            fw = f"{w}/{f.get('field_id')}"
            c.need(f, {"field_id": str, "label": str, "data_type": str, "mandatory": bool, "example": None}, fw)
            c.pattern(f.get("field_id"), r"[a-z][a-z0-9_]*", fw)
            c.enum(f.get("data_type"), DTYPES, fw)
            if f.get("data_type") == "enum" and not f.get("enum_values"):
                c.err(fw, "enum field needs enum_values")
            ex = f.get("example")
            if isinstance(ex, str) and f.get("data_type") == "string" and not ex.startswith("ILLUS-") and d.get("_illustrative"):
                c.err(fw, "illustrative string example must start with 'ILLUS-'")
            if f.get("data_type") == "date" and isinstance(ex, str) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", ex):
                c.err(fw, "date example must be YYYY-MM-DD")
            allf.add(f.get("field_id"))
    canon = d.get("canonical_fields")
    if canon is not None:
        missing = allf - set(canon)
        if missing:
            c.err(n, f"fields not in canonical_fields: {sorted(missing)}")
    reg["fields"] = allf
    reg["fields_by_dt"] = {fl.get("document_type_id"): {f.get("field_id") for f in fl.get("fields") or []} for fl in fls}


RULES = {"exact", "normalised_text", "fuzzy_text", "date_equal", "date_within_range", "numeric_equal",
         "numeric_sum_equals", "day_count_equals"}


def v_consistency_checks(c, d, reg):
    n = "consistency_checks"
    chks = items(c, d, "checks", n)
    c.unique(chks, "check_id", n)
    for x in chks:
        w = f"{n}/{x.get('check_id')}"
        c.need(x, {"check_id": str, "name": str, "category": str, "fields_compared": list,
                   "document_type_ids": list, "matching_rule": str, "client_confirmed": bool}, w)
        if "tolerance" not in x:
            c.err(w, "missing key 'tolerance' (use null if none)")
        elif x["tolerance"] is not None:
            t = x["tolerance"]
            if not (isinstance(t, dict) and "type" in t and isinstance(t.get("value"), (int, float))):
                c.err(w, "tolerance must be null or {type, value:number}")
        c.pattern(x.get("check_id"), r"CHK-\d{3}", w)
        c.enum(x.get("category"), {"identity", "dates", "medical", "financial", "policy"}, w)
        c.enum(x.get("matching_rule"), RULES, w)
        for dt in x.get("document_type_ids", []):
            if dt not in reg.get("dt", set()):
                c.err(w, f"document type {dt} not defined")
        for f in x.get("fields_compared", []):
            if f not in reg.get("fields", set()):
                c.err(w, f"field {f} not defined in extraction_fields")
        # every compared field must be extractable from at least one listed document
        fbd = reg.get("fields_by_dt", {})
        for f in x.get("fields_compared", []):
            if not any(f in fbd.get(dt, set()) for dt in x.get("document_type_ids", [])):
                c.err(w, f"field {f} not extracted from any of its document types")


def v_policy_clause_categories(c, d, reg):
    n = "policy_clause_categories"
    cats = items(c, d, "categories", n)
    c.unique(cats, "id", n)
    for x in cats:
        w = f"{n}/{x.get('id')}"
        c.need(x, {"id": str, "name": str, "trigger_fields": list, "date_check": bool, "client_confirmed": bool}, w)
        c.pattern(x.get("id"), r"PCC-\d{2}", w)
        for f in x.get("trigger_fields", []):
            if f not in reg.get("fields", set()):
                c.err(w, f"trigger field {f} not defined in extraction_fields")
        if x.get("date_check"):
            b = x.get("date_window_basis")
            if b not in reg.get("fields", set()):
                c.err(w, f"date_window_basis {b!r} must be a defined field")


def v_report_templates(c, d, reg):
    n = "report_templates"
    tpls = items(c, d, "templates", n)
    c.unique(tpls, "id", n)
    for t in tpls:
        w = f"{n}/{t.get('id')}"
        c.need(t, {"id": str, "report_type": str, "author_role": str, "sections": list}, w)
        c.enum(t.get("report_type"), {"OUT-07 Claim Assessment Note", "OUT-08 Investigation Report"}, w)
        c.enum(t.get("author_role"), ROLES, w)
        secs = t.get("sections", [])
        c.unique(secs, "section_no", w)
        auth = [s.get("authoring") for s in secs]
        for s in secs:
            sw = f"{w}/section {s.get('section_no')}"
            c.need(s, {"section_no": int, "title": str, "authoring": str}, sw)
            c.enum(s.get("authoring"), {"ai_draftable", "ai_assisted", "human_only", "workflow"}, sw)
            for r in s.get("contributor_roles", []):
                c.enum(r, ROLES, sw)
        if "human_only" not in auth:
            c.err(w, "at least one human_only section expected (FR-041: conclusions are written by the author)")


SCOPES = {"Y", "A", "T", "-", "A-medical"}


def v_roles_permissions(c, d, reg):
    n = "roles_permissions"
    roles = d.get("roles", [])
    ids = c.unique(roles, "id", n)
    for r in roles:
        c.enum(r.get("id"), ROLES, f"{n}/roles")
    perms = items(c, d, "permissions", n)
    c.unique(perms, "function_id", n)
    c.unique(perms, "function", n)
    for p in perms:
        w = f"{n}/{p.get('function_id')}"
        c.need(p, {"function_id": str, "function": str, "grants": dict}, w)
        for role, scope in p.get("grants", {}).items():
            if role not in ids:
                c.err(w, f"role {role} not listed in roles")
            c.enum(scope, SCOPES, w)
        # BR-001/BR-004 guard: no first-wave author role may approve
        if p.get("function") == "Approve report":
            for role, scope in p.get("grants", {}).items():
                if scope != "-" and role in {"R-CA", "R-CIO"}:
                    c.err(w, f"{role} is a report author and must not approve (BR-004)")


def v_case_statuses(c, d, reg):
    n = "case_statuses"
    sts = d.get("statuses", [])
    sids = c.unique(sts, "id", n)
    c.unique(sts, "name", n)
    targets = sids | set(d.get("special_targets", []))
    trs = items(c, d, "transitions", n)
    c.unique(trs, "id", n)
    pairs = set()
    for t in trs:
        w = f"{n}/{t.get('id')}"
        c.need(t, {"id": str, "from": str, "to": str, "trigger": str, "actor_roles": list}, w)
        if t.get("from") not in sids:
            c.err(w, f"from {t.get('from')} not a status")
        if t.get("to") not in targets:
            c.err(w, f"to {t.get('to')} not a status")
        for r in t.get("actor_roles", []):
            c.enum(r, ROLES | {"SYSTEM"}, w)
        pr = (t.get("from"), t.get("to"))
        if pr in pairs:
            c.err(w, f"duplicate transition {pr}")
        pairs.add(pr)
    for s in sts:
        if re.search(r"approv|reject|repudiat", s.get("name", ""), re.I) and "report" not in s.get("name", "").lower():
            c.err(n, f"status {s.get('name')} looks like a claim decision (BR-001)")
    reach = {t.get("to") for t in trs} | {t.get("from") for t in trs}
    for s in sids - reach:
        c.err(n, f"status {s} has no transitions")


def load(cfg_dir, name):
    for fn in (f"{name}.json", f"{name}.sample.json"):
        p = os.path.join(cfg_dir, fn)
        if os.path.exists(p):
            with open(p, encoding="utf-8") as fh:
                return fn, json.load(fh)
    return None, None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    cfg_dir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "config-templates")
    reg, total = {}, 0
    for name in NAMES:
        c = Ctx()
        fn, d = load(cfg_dir, name)
        if d is None:
            print(f"FAIL  {name}: file not found")
            total += 1
            continue
        if not os.path.exists(os.path.join(cfg_dir, f"{name}.schema.json")):
            c.err(name, "matching .schema.json missing")
        header(c, d, name)
        globals()[f"v_{name}"](c, d, reg)
        flag = " (illustrative)" if d.get("_illustrative") else ""
        print(f"{'PASS' if not c.errors else 'FAIL'}  {fn}{flag}")
        for e in c.errors:
            print(f"      - {e}")
        total += len(c.errors)
    print(f"\n{len(NAMES)} files checked, {total} error(s).")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())

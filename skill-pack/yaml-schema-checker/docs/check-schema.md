# Validate YAML Schemas

Run the schema validator against your YAML files. The validator also extracts SAE (Schema Annotation Encoding) metadata if present:

```bash
python3 scripts/schema-validator.py SKILL.md
```

SAE is a convention used by YAML toolchains for preserving formatting metadata and schema references in document headers. The validator reads these annotations to determine which schema to apply during validation.

# Containers for CRISPIN

CRISPIN uses the BAGEL and drugZ images published from [CCBR/Dockers2](https://github.com/CCBR/Dockers2):

- `nciccbr/crispin_bagel_2.0:0.1.0`
- `nciccbr/crispin_drugz:0.1.0`

These tags remain unchanged, so no runtime image switch is needed. If either tag changes, update `conf/containers.config`, `nextflow_schema.json`, and the corresponding defaults in `docs/params.md` together. The recipes and build contexts are maintained in Dockers2.

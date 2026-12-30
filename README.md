# HG-OA-ResMAPPO · v1.0.0

Reproduction materials for *Health-Gated Leg-as-Agent Residual MAPPO for Fault-Tolerant Hierarchical Legged Locomotion*.

## Download and verify

Get the 20 numbered ZIP archives, ARCHIVES.csv and unpack.py from the [v1.0.0 release](https://github.com/yux11180821/HG-OA-ResMAPPO/releases/tag/v1.0.0). Save them together in one directory. The repository also carries the [standalone source and configuration package](01_Source_and_configs.zip), the [archive index](ARCHIVES.csv) and the [verification utility](unpack.py). GitHub's automatic source archives contain only the repository files. Use the numbered release assets for the data and weights.

Run `python unpack.py` with Python 3.10 or later. This checks the archive digests, extracts 773 files into a new HG-OA-ResMAPPO directory and runs the included verification program. Alternatively, extract all 20 archives into a common directory, enter HG-OA-ResMAPPO and run `python verify.py`. See the README in the extracted directory for commands and data definitions.

## Contents

| Number | Contents |
| --- | --- |
| 01 | Source, configurations, analysis code, verification script, manifests and documentation |
| 02 | Simulation assets and upstream licenses |
| 03 | Original evaluation data, including 335,424 episode records |
| 04 | 40 available final checkpoints in eight archives |
| 05–06 | Additional original-code evaluations and training logs |
| 07 | Independent replication with its own implementation |
| 08 | Separate diagnostic replays |

The original manuscript tables use the evaluation data in 03. Treat the two follow-ups and diagnostic replays separately. The [checkpoint inventory](checkpoints_manifest.csv) lists the included files. The [coverage table](checkpoint_coverage.csv) identifies 69 additional checkpoints unavailable in this release. The [CSV inventory](evaluation_csv_inventory.csv) records the source and digest of each evaluation file.

The research team permits downloads and academic verification of its materials. Other uses require separate permission. See [LICENSE.txt](LICENSE.txt) for scope and third-party terms.

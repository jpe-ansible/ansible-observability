# Changelog

## [0.32.8](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.7...v0.32.8) (2027-01-02)


### Bug Fixes

* **inventory:** connect the Docker guests ([#126](https://github.com/jpe-ansible/ansible-observability/issues/126)) ([2be5bdf](https://github.com/jpe-ansible/ansible-observability/commit/2be5bdff90e077e62cbb4c1ced36f72bddf08bec))

## [0.32.7](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.6...v0.32.7) (2027-01-02)


### Bug Fixes

* **clickhouse:** keep the query and part logs for good ([#125](https://github.com/jpe-ansible/ansible-observability/issues/125)) ([d3efd93](https://github.com/jpe-ansible/ansible-observability/commit/d3efd931b8010ece015513125a29f970b212c1b4))

## [0.32.6](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.5...v0.32.6) (2027-01-02)


### Bug Fixes

* **inventory:** load the network list with a read-only login ([#123](https://github.com/jpe-ansible/ansible-observability/issues/123)) ([15c6770](https://github.com/jpe-ansible/ansible-observability/commit/15c67709568b67b9655ce954a28eeefd599cbcbb))

## [0.32.5](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.4...v0.32.5) (2027-01-02)


### Bug Fixes

* **playbooks:** check a role's inputs only in its own runs ([#121](https://github.com/jpe-ansible/ansible-observability/issues/121)) ([2fd6e0d](https://github.com/jpe-ansible/ansible-observability/commit/2fd6e0df3476a79c39ed5ccf957fe5827e9c1419))

## [0.32.4](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.3...v0.32.4) (2027-01-02)


### Bug Fixes

* **grafana-plugins:** upload with the options the object store supports ([#119](https://github.com/jpe-ansible/ansible-observability/issues/119)) ([a939202](https://github.com/jpe-ansible/ansible-observability/commit/a93920233ab716145e78eda30139bed5fc54dd54))

## [0.32.3](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.2...v0.32.3) (2027-01-02)


### Performance Improvements

* **grafana-plugins:** mirror only the Linux build of each plugin ([#117](https://github.com/jpe-ansible/ansible-observability/issues/117)) ([51c1ca3](https://github.com/jpe-ansible/ansible-observability/commit/51c1ca39f1d552e263592d5f9ded6c0ad7bc1d4e))

## [0.32.2](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.1...v0.32.2) (2027-01-02)


### Bug Fixes

* **unifi:** check the collector's inputs only in its own runs ([#112](https://github.com/jpe-ansible/ansible-observability/issues/112)) ([e58b6c7](https://github.com/jpe-ansible/ansible-observability/commit/e58b6c70f85d314bcec6d999471154eb5b87af83))

## [0.32.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.32.0...v0.32.1) (2027-01-02)


### Bug Fixes

* **grafana:** read the plugin catalog in check runs too ([#114](https://github.com/jpe-ansible/ansible-observability/issues/114)) ([2527ad7](https://github.com/jpe-ansible/ansible-observability/commit/2527ad7aa09c0fcce84d8c3cb503d8b21ec2a5d8))

## [0.32.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.31.1...v0.32.0) (2027-01-02)


### Features

* **prometheus:** deploy and scrape the backup server exporter ([#110](https://github.com/jpe-ansible/ansible-observability/issues/110)) ([6896e6f](https://github.com/jpe-ansible/ansible-observability/commit/6896e6fc8011773da58be082c2c8f9d6c7df8f62))

## [0.31.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.31.0...v0.31.1) (2027-01-02)


### Bug Fixes

* **grafana:** measure the age of a rule against the interval of its group ([#108](https://github.com/jpe-ansible/ansible-observability/issues/108)) ([605d763](https://github.com/jpe-ansible/ansible-observability/commit/605d763a53674f24cc9285262de070cf1e324652))

## [0.31.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.30.1...v0.31.0) (2027-01-01)


### Features

* **prometheus:** keep the count of systemd units per state ([#105](https://github.com/jpe-ansible/ansible-observability/issues/105)) ([fc30f6d](https://github.com/jpe-ansible/ansible-observability/commit/fc30f6de121961ac78a6b1f783b628b6789661b8))

## [0.30.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.30.0...v0.30.1) (2027-01-01)


### Bug Fixes

* **status-post:** show the whole message in a check run ([#102](https://github.com/jpe-ansible/ansible-observability/issues/102)) ([c5fa349](https://github.com/jpe-ansible/ansible-observability/commit/c5fa349bce5a2f2e571f636a29c2a7bfa2236996))

## [0.30.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.29.1...v0.30.0) (2027-01-01)


### Features

* **status-post:** post the status reports from here ([#99](https://github.com/jpe-ansible/ansible-observability/issues/99)) ([db680d7](https://github.com/jpe-ansible/ansible-observability/commit/db680d7fb894d1be346b23f1e31fd34701795a5d))

## [0.29.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.29.0...v0.29.1) (2027-01-01)


### Bug Fixes

* **grafana-plugins:** decide the mirror sync from the published manifest ([#98](https://github.com/jpe-ansible/ansible-observability/issues/98)) ([bb1d00b](https://github.com/jpe-ansible/ansible-observability/commit/bb1d00bcc8ee0ffe31723a56286e6c8e436c26f0))

## [0.29.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.28.0...v0.29.0) (2026-12-31)


### Features

* **baseline:** cover every managed guest ([#82](https://github.com/jpe-ansible/ansible-observability/issues/82)) ([d03e89d](https://github.com/jpe-ansible/ansible-observability/commit/d03e89d2eaf024b7094d3af9f03c6b1f1a07626f))

## [0.28.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.27.0...v0.28.0) (2026-12-31)


### Features

* **langfuse:** add a play that renews the Redis password ([#69](https://github.com/jpe-ansible/ansible-observability/issues/69)) ([0be9448](https://github.com/jpe-ansible/ansible-observability/commit/0be944874677f72d3f141d7c9575a0d94f91b853))

## [0.27.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.26.0...v0.27.0) (2026-12-31)


### Features

* **prometheus:** log in to the Home Assistant scrape ([#93](https://github.com/jpe-ansible/ansible-observability/issues/93)) ([4e7fb7a](https://github.com/jpe-ansible/ansible-observability/commit/4e7fb7ab03fb18bfe34a8a3a8ecb4eb83317d71e))

## [0.26.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.25.0...v0.26.0) (2026-12-31)


### Features

* deploy ClickHouse and Langfuse from the collection ([#68](https://github.com/jpe-ansible/ansible-observability/issues/68)) ([4d329a0](https://github.com/jpe-ansible/ansible-observability/commit/4d329a0cd8c4f174ce17d280f70b3f309fa03b20))

## [0.25.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.24.0...v0.25.0) (2026-12-31)


### Features

* **prometheus:** keep the package metrics of the guests ([#84](https://github.com/jpe-ansible/ansible-observability/issues/84)) ([7518edc](https://github.com/jpe-ansible/ansible-observability/commit/7518edc6b8015fdbb757195ba89c3187b3e56539))

## [0.24.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.23.0...v0.24.0) (2026-12-31)


### Features

* **inventory:** share the rclone version ([#62](https://github.com/jpe-ansible/ansible-observability/issues/62)) ([0525e56](https://github.com/jpe-ansible/ansible-observability/commit/0525e56f4bf23a14197ad628c333e2ae2f2e420a))

## [0.23.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.22.2...v0.23.0) (2026-12-31)


### Features

* **prometheus:** scrape comin on both Macs ([#86](https://github.com/jpe-ansible/ansible-observability/issues/86)) ([c0bc5e7](https://github.com/jpe-ansible/ansible-observability/commit/c0bc5e7af395f34ee8f8524c59b658586ac0c0bb))


### Bug Fixes

* **cribl_edge:** keep the access lines of agent calls ([#88](https://github.com/jpe-ansible/ansible-observability/issues/88)) ([5c74c28](https://github.com/jpe-ansible/ansible-observability/commit/5c74c2857b516fb9a7f96ab579e849518e338d59))

## [0.22.2](https://github.com/jpe-ansible/ansible-observability/compare/v0.22.1...v0.22.2) (2026-12-31)


### Bug Fixes

* **ansible:** read host facts in every run ([#85](https://github.com/jpe-ansible/ansible-observability/issues/85)) ([d3896a5](https://github.com/jpe-ansible/ansible-observability/commit/d3896a5a4dd06604382b31b7243db8e84e3987ab))

## [0.22.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.22.0...v0.22.1) (2026-12-30)


### Bug Fixes

* **deps:** take ansible.utils from its git source ([#80](https://github.com/jpe-ansible/ansible-observability/issues/80)) ([095fb10](https://github.com/jpe-ansible/ansible-observability/commit/095fb10fed0398b8aa5ac00b00b8678895173473))

## [0.22.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.21.1...v0.22.0) (2026-12-30)


### Features

* add cAdvisor and Grafana plugin sync plays ([#78](https://github.com/jpe-ansible/ansible-observability/issues/78)) ([b48a14d](https://github.com/jpe-ansible/ansible-observability/commit/b48a14ddf7ad897923206ce45652c682cc4942a6))
* **observability:** add cAdvisor and Grafana plugin sync plays ([b48a14d](https://github.com/jpe-ansible/ansible-observability/commit/b48a14ddf7ad897923206ce45652c682cc4942a6))

## [0.21.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.21.0...v0.21.1) (2026-12-30)


### Bug Fixes

* **renovate:** read the Phoenix image tags ([#74](https://github.com/jpe-ansible/ansible-observability/issues/74)) ([f87a341](https://github.com/jpe-ansible/ansible-observability/commit/f87a3415c573b1b6fdc6b132ed1af543a5e00432))

## [0.21.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.20.0...v0.21.0) (2026-12-29)


### Features

* **phoenix:** add the play for the trace store ([#72](https://github.com/jpe-ansible/ansible-observability/issues/72)) ([3798583](https://github.com/jpe-ansible/ansible-observability/commit/3798583b44389e8fd535fe740f3820e762e56107))

## [0.20.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.19.0...v0.20.0) (2026-12-29)


### Features

* **cribl_edge:** use the credential rules of Cribl Stream ([#70](https://github.com/jpe-ansible/ansible-observability/issues/70)) ([892d4bb](https://github.com/jpe-ansible/ansible-observability/commit/892d4bb78afd7af570e8909901bde2af6bc3f354))

## [0.19.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.18.0...v0.19.0) (2026-12-29)


### Features

* upgrade the packages of our guests with their own playbook ([#66](https://github.com/jpe-ansible/ansible-observability/issues/66)) ([3ca71bf](https://github.com/jpe-ansible/ansible-observability/commit/3ca71bfd03e3894598905a13d626ee7cfd74cd7a))

## [0.18.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.17.1...v0.18.0) (2026-12-28)


### Features

* **grafana:** send usage reset notices to the AI news channel ([#61](https://github.com/jpe-ansible/ansible-observability/issues/61)) ([ca8517b](https://github.com/jpe-ansible/ansible-observability/commit/ca8517ba0fdca5043eaa1742f40af9a4515498e4))

## [0.17.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.17.0...v0.17.1) (2026-12-28)


### Bug Fixes

* private application names out in status fixture ([#58](https://github.com/jpe-ansible/ansible-observability/issues/58)) ([b2cef16](https://github.com/jpe-ansible/ansible-observability/commit/b2cef16f693e6c3fb6310aa1576a345dd66c4dd1))

## [0.17.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.16.1...v0.17.0) (2026-12-28)


### Features

* copy the public Cribl Packs Dispensary to the object store ([#53](https://github.com/jpe-ansible/ansible-observability/issues/53)) ([9a8e762](https://github.com/jpe-ansible/ansible-observability/commit/9a8e7620eb5f2e7944a638b3482733fc90a3a616))

## [0.16.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.16.0...v0.16.1) (2026-12-27)


### Bug Fixes

* **cribl_stream:** drop the unused chat webhook setting ([#54](https://github.com/jpe-ansible/ansible-observability/issues/54)) ([02ee753](https://github.com/jpe-ansible/ansible-observability/commit/02ee753a92506c01a9bc0857bb226555a5bbc15f))

## [0.16.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.15.0...v0.16.0) (2026-12-27)


### Features

* **cribl_stream:** read an optional second shared HEC token ([#50](https://github.com/jpe-ansible/ansible-observability/issues/50)) ([841e081](https://github.com/jpe-ansible/ansible-observability/commit/841e081d355c577eb11e3cf47418c72d75dad7af))

## [0.15.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.14.0...v0.15.0) (2026-12-27)


### Features

* **cribl_stream:** add the settings of the GitHub event source ([#48](https://github.com/jpe-ansible/ansible-observability/issues/48)) ([51d512d](https://github.com/jpe-ansible/ansible-observability/commit/51d512d98753f041eb87ed42f33caf48e17b2786))

## [0.14.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.13.1...v0.14.0) (2026-12-27)


### Features

* **cribl_edge:** use the managed admin password ([#46](https://github.com/jpe-ansible/ansible-observability/issues/46)) ([9d3efe8](https://github.com/jpe-ansible/ansible-observability/commit/9d3efe88714610427d1a7392bc805e87f80c21c8))

## [0.13.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.13.0...v0.13.1) (2026-12-27)


### Bug Fixes

* **cribl-stream:** restart one node at a time ([#44](https://github.com/jpe-ansible/ansible-observability/issues/44)) ([7d4962e](https://github.com/jpe-ansible/ansible-observability/commit/7d4962e9195c97905b01865b47c4bd2d9b7ba7e0))

## [0.13.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.12.1...v0.13.0) (2026-12-27)


### Features

* **inventory:** hold the values that the collection roles read from the environment ([#35](https://github.com/jpe-ansible/ansible-observability/issues/35)) ([3767d48](https://github.com/jpe-ansible/ansible-observability/commit/3767d4883d528d763a7c840933cedb038ec55c21))

## [0.12.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.12.0...v0.12.1) (2026-12-26)


### Bug Fixes

* **deps:** take every collection from its source repository ([#40](https://github.com/jpe-ansible/ansible-observability/issues/40)) ([55b37e7](https://github.com/jpe-ansible/ansible-observability/commit/55b37e7ef723c3b85e7fb3e7d78d58aefbec50c5))

## [0.12.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.11.0...v0.12.0) (2026-12-26)


### Features

* **prometheus:** scrape the request counts of the shared Mac model ([#38](https://github.com/jpe-ansible/ansible-observability/issues/38)) ([a30b1c6](https://github.com/jpe-ansible/ansible-observability/commit/a30b1c609f50216d031e9026deedd6fcdd1da2fc))

## [0.11.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.10.0...v0.11.0) (2026-12-26)


### Features

* **cribl_edge:** deploy Cribl Edge and its packs ([52d44d4](https://github.com/jpe-ansible/ansible-observability/commit/52d44d41e72a4e2f1dac8e687e7d43ea0668815a))
* **cribl_edge:** deploy Cribl Edge and its packs ([#36](https://github.com/jpe-ansible/ansible-observability/issues/36)) ([52d44d4](https://github.com/jpe-ansible/ansible-observability/commit/52d44d41e72a4e2f1dac8e687e7d43ea0668815a))
* **cribl-edge:** deploy Cribl Edge and its packs from this repository ([645edf6](https://github.com/jpe-ansible/ansible-observability/commit/645edf69ab319f1afa03be4696ba7ccf1b2dc7fb))


### Bug Fixes

* **cribl-edge:** read the trace store keys from OpenBao ([42966d4](https://github.com/jpe-ansible/ansible-observability/commit/42966d4bc9ff640e01e39f575573e64fe75ff949))
* **tests:** expect each Edge setting to stop with its own message ([b5b5fdd](https://github.com/jpe-ansible/ansible-observability/commit/b5b5fdd2a6c4436c7d8b3f34a5164e7aeb89251f))

## [0.10.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.9.0...v0.10.0) (2026-12-25)


### Features

* **cribl_stream:** name the organizations whose Actions data is collected ([#32](https://github.com/jpe-ansible/ansible-observability/issues/32)) ([53e9f0e](https://github.com/jpe-ansible/ansible-observability/commit/53e9f0eda55748b41a03e7197be1e2cc17975ba2))

## [0.9.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.8.0...v0.9.0) (2026-12-25)


### Features

* deploy the home pages and the wall ([#26](https://github.com/jpe-ansible/ansible-observability/issues/26)) ([0418079](https://github.com/jpe-ansible/ansible-observability/commit/0418079e27849d4a399ffad28ceca5c44366c9ff))

## [0.8.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.7.0...v0.8.0) (2026-12-24)


### Features

* **status:** alert the critical topic when Home Assistant is down for an hour ([#27](https://github.com/jpe-ansible/ansible-observability/issues/27)) ([6856ad8](https://github.com/jpe-ansible/ansible-observability/commit/6856ad871cf34945c975b284b48811a963be904b))

## [0.7.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.6.1...v0.7.0) (2026-12-24)


### Features

* **cribl_stream:** send the Home Assistant metrics to Splunk ([#24](https://github.com/jpe-ansible/ansible-observability/issues/24)) ([9d47549](https://github.com/jpe-ansible/ansible-observability/commit/9d47549988d41105b6e0c34e25070e6ce13a3b42))

## [0.6.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.6.0...v0.6.1) (2026-12-24)


### Bug Fixes

* give ntfy and the status page the values they read ([#21](https://github.com/jpe-ansible/ansible-observability/issues/21)) ([c2081dc](https://github.com/jpe-ansible/ansible-observability/commit/c2081dc4bca91822a355e63db8bf9c6e6c762bf4))

## [0.6.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.5.0...v0.6.0) (2026-12-24)


### Features

* **notifications:** deploy ntfy, the status page and the watchdog ([#18](https://github.com/jpe-ansible/ansible-observability/issues/18)) ([39e2b7d](https://github.com/jpe-ansible/ansible-observability/commit/39e2b7dc5f1e67f8c17e1ec06298b3d4c1947429))

## [0.5.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.4.3...v0.5.0) (2026-12-24)


### Features

* **grafana:** keep the sleeping internet line silent at night ([#17](https://github.com/jpe-ansible/ansible-observability/issues/17)) ([990c766](https://github.com/jpe-ansible/ansible-observability/commit/990c76698e9d01f39dd828ed226b4e74ddd0f9f5))

## [0.4.3](https://github.com/jpe-ansible/ansible-observability/compare/v0.4.2...v0.4.3) (2026-12-23)


### Bug Fixes

* **inventory:** keep one guest per name for every reader ([#15](https://github.com/jpe-ansible/ansible-observability/issues/15)) ([936857c](https://github.com/jpe-ansible/ansible-observability/commit/936857c3f846922a8390e95f18748ba5e5d231dd))

## [0.4.2](https://github.com/jpe-ansible/ansible-observability/compare/v0.4.1...v0.4.2) (2026-12-23)


### Bug Fixes

* **inventory:** read the container when a machine has its name ([#13](https://github.com/jpe-ansible/ansible-observability/issues/13)) ([f955f77](https://github.com/jpe-ansible/ansible-observability/commit/f955f772e46c200c07e73b6b738973f5c386d446))

## [0.4.1](https://github.com/jpe-ansible/ansible-observability/compare/v0.4.0...v0.4.1) (2026-12-23)


### Bug Fixes

* **inventory:** give Grafana the object storage address ([#11](https://github.com/jpe-ansible/ansible-observability/issues/11)) ([8ab4d5b](https://github.com/jpe-ansible/ansible-observability/commit/8ab4d5b1fe16cd2b32a9dfe18bc6e486ef0f6087))

## [0.4.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.3.0...v0.4.0) (2026-12-23)


### Features

* **monitoring:** run the nightly Grafana check from here ([#8](https://github.com/jpe-ansible/ansible-observability/issues/8)) ([8e65590](https://github.com/jpe-ansible/ansible-observability/commit/8e6559070317450f4aaa640ab58b3d97ec56fc21))


### Bug Fixes

* **inventory:** load without a git mirror guest ([#9](https://github.com/jpe-ansible/ansible-observability/issues/9)) ([61a46b6](https://github.com/jpe-ansible/ansible-observability/commit/61a46b635051534c0ea7c6e428a7154ebf6d2b09))

## [0.3.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.2.0...v0.3.0) (2026-12-23)


### Features

* **monitoring:** deploy Cribl Stream and Prometheus ([#6](https://github.com/jpe-ansible/ansible-observability/issues/6)) ([5ced41c](https://github.com/jpe-ansible/ansible-observability/commit/5ced41c7bf0555e615b0d45bb80ffd3fe265e5d8))

## [0.2.0](https://github.com/jpe-ansible/ansible-observability/compare/v0.1.0...v0.2.0) (2026-12-23)


### Features

* **grafana:** deploy Grafana from this repository ([#3](https://github.com/jpe-ansible/ansible-observability/issues/3)) ([6a5da3a](https://github.com/jpe-ansible/ansible-observability/commit/6a5da3aebc1e827b6660b75224db22d92a20716e))

## 0.1.0 (2026-12-23)


### Features

* **unifi_metrics:** deploy the UniFi collector from this repository ([#1](https://github.com/jpe-ansible/ansible-observability/issues/1)) ([c422526](https://github.com/jpe-ansible/ansible-observability/commit/c422526a3ee0ebe7d542576a9a8854d402dc7434))

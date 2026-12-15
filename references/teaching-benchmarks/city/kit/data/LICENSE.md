# 地理数据与教学假设

© OpenStreetMap contributors，按 [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/) 提供。见 [OpenStreetMap 版权和署名](https://www.openstreetmap.org/copyright)。来源为 [Geofabrik 上海下载页](https://download.geofabrik.de/asia/china/shanghai.html)，快照时间 2026-12-12 21:21:21 UTC。[提取文件](https://download.geofabrik.de/asia/china/shanghai/shanghai-261212.osm.pbf) 的 SHA-256 为 7bc3555c8d0df513d0428df2b99532dc8aa854eeb5fba87611d96be490ec1b40。历史下载若下架，随附的机器可读子集仍能离线运行。

适配后的数据库 city.json、metrics.json（含抽样、几何简化、服务点、选中范围、投影和距离）一并按 ODbL 1.0 提供。转交地图请保留署名、许可及机器可读数据库的获取途径。OSM 的 w、n、r 分别指 way、node、relation；点号后为本地拆分编号。投影 EPSG 32651 减去米制原点 [356291, 3456849]。坐标序列交错存储 x、y，区块、建筑、水体等为环列表。坐标保留 0.1 m，并有 0.65 m 级线段简化。本次提取非完整城市数据库，受范围、标签筛选、更新与缺测影响。街区代表点用于定位，不能作为出入口。街名依据周边有名道路命名。

三份 GeoJSON 及合并索引 constraints.json 是本案例手工构造的教学情境，training.json 为给定序号的指标假设。其具体构造过程见 tools/prepare.py。baseline.json 是用户既有案例中的 200 条独立模拟记录，只用于比较旧算法，不属于地图数据。未授予随意转发原案例资料的权利。第三方程序组件见根目录 THIRD-PARTY.txt。
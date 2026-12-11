# HisRePOnto

HisRePOnto（Historical Research Process Ontology）は、歴史研究の過程を記述するためのオントロジーです。問いを立て、史料を集めて編集し、そこから歴史的知識を取り出し、知識どうしを結びつけて歴史記述にまとめ、叙述として発表するまでの過程を、RDFで記述できます。[PROV-O](https://www.w3.org/TR/prov-o/) と [HiCO](http://purl.org/emmedi/hico) をもとにしており、[CiTO](http://purl.org/spar/cito) と [schema.org](https://schema.org/) の語彙も使います。

HisRePOnto is an ontology for describing the process of historical research, from problematization and source collection to interpretation, colligation and narration. It builds on PROV-O and HiCO.

## 研究過程の探索ページ

サンプルデータの研究過程を、ネットワークとしてブラウザで探索できます。

https://hisreponto.github.io/HisRePOnto/viewer/

## ファイル

| ファイル | 内容 |
|---|---|
| `HisRePO.ttl` | オントロジー本体（Turtle） |
| `sample.ttl` | サンプル1：一つの研究の過程の記述 |
| `sample2.ttl` | サンプル2：論文「Inscriptions as data」の研究過程の記述 |
| `viewer/` | 研究過程の探索ページ |

## 主なクラス

研究活動（`prov:Activity` の下位クラス）

- `Problematizing`（問題化）、`Collecting`（収集）
- `Interpreting`（解釈、`hico:InterpretationAct` の下位クラス）とその下位クラス `SourceEditing`（史料の編集）、`Extracting`（歴史的知識の抽出）、`Colligating`（統合）
- `Narrating`（叙述）

研究活動が生み出すもの・用いるもの（`prov:Entity` の下位クラス）

- `Question`（問い）
- `Source`（史料・文献・データ）とその下位クラス `PrimarySource`、`SecondarySource`
- `HistoricalKnowledge`（歴史的知識）、`HistoricalDescription`（歴史記述）
- `Colligation`（知識どうしの論理関係）。種類は `ColligationType` の `AsAResult`、`Enables`、`Hence`、`Specific` で表します。

## サンプル2について

`sample2.ttl` は、次の論文と、公開されているスクリプト・データに基づいて、その研究過程をHisRePOntoで記述した**非公式の解釈**です。問い、歴史的知識、歴史記述、論理関係の区分と文言は、論文の内容を日本語で要約・再構成したもので、論文の著者による確認を経ていません。

> Heřmánková, P., Kaše, V., & Sobotková, A. (2021). Inscriptions as data: digital epigraphy in macro-historical perspective. *Journal of Digital History*, 1(1). https://doi.org/10.1515/JDH-2021-1004 （CC BY 4.0）

## 探索ページの更新

`viewer/index.html` は、`viewer/template.html` にサンプルデータを埋め込んで生成しています。`.ttl` やテンプレートを編集したら、次のコマンドで生成し直してから `main` にプッシュしてください。

```sh
python3 viewer/build.py
```

ページの「Turtleを開く」から、手元のTurtleファイルを読み込んで表示することもできます。

## ライセンス

- **オントロジーとサンプルデータ**（`HisRePO.ttl`、`sample.ttl`、`sample2.ttl`）：[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。全文は [`LICENSE`](LICENSE) にあります。
- **探索ページのプログラム**（`viewer/`）：[MIT License](viewer/LICENSE)。ただし `viewer/index.html` に埋め込まれたサンプルデータはCC BY 4.0です。
- **同梱ライブラリ**：[N3.js](https://github.com/rdfjs/N3.js) 1.17.2（`viewer/vendor/`）は、その作者によるMIT Licenseで配布されています（[`viewer/vendor/n3-LICENSE.md`](viewer/vendor/n3-LICENSE.md)）。

# ChartSpec

ChartSpec 的公开协议结构。 / Public contract for chart spec.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**version** | **int** | 字段 version / version field。 |
**type** | **str** | 类型判别值 / type discriminator。 |
**title** | **str** | 标题 / title。 |
**subtitle** | **str** | 字段 subtitle / subtitle field。 | [optional]
**category_column** | **str** | 类目轴列名；无类目轴的 V2 图表（如散点图、桑基图、热力图）可省略或为 null。 / Category axis column name; omitted or null for V2 charts without a category axis (such as scatter, Sankey, or heatmap). | [optional]
**category_type** | **str** | 类目轴类型（CATEGORY / TIME）；无类目轴的 V2 图表可省略或为 null。 / Category axis type (CATEGORY / TIME); omitted or null for V2 charts without a category axis. | [optional]
**orientation** | **str** | 字段 orientation / orientation field。 |
**series** | [**List[ChartSeries]**](ChartSeries.md) | 字段 series / series field。 |
**legend** | **bool** | 字段 legend / legend field。 |
**data_zoom** | **str** | 字段 dataZoom / data zoom field。 |
**null_policy** | **str** | 字段 nullPolicy / null policy field。 |
**x_column** | **str** | 散点图或二维图表 X 轴列名（V2）。 / X-axis column name for scatter or 2D charts (V2). | [optional]
**x_axis_type** | **str** | 散点图 X 轴语义类型（VALUE / TIME，V2）。 / Semantic X-axis type for scatter charts (VALUE / TIME, V2). | [optional]
**x_number_format** | [**ChartNumberFormat**](ChartNumberFormat.md) | 散点图数值 X 轴格式化配置（V2）。 / Number formatting configuration for numeric X-axis in scatter charts (V2). | [optional]
**y_column** | **str** | 二维图表（如热力图）Y 轴列名（V2）。 / Y-axis column name for 2D charts such as heatmaps (V2). | [optional]
**group_column** | **str** | 分组列名（如散点图系列分组，V2）。 / Grouping column name (such as series grouping in scatter charts, V2). | [optional]
**size_column** | **str** | 气泡图点大小绑定列名（V2）。 / Column name controlling point size in bubble/scatter charts (V2). | [optional]
**label_column** | **str** | 数据点标签列名（V2）。 / Column name providing point labels (V2). | [optional]
**boxplot_mode** | **str** | 箱线图数据输入模式（RAW 原始明细 / PRECOMPUTED 预聚合五数，V2）。 / Boxplot data input mode (RAW detail rows or PRECOMPUTED five-number summary, V2). | [optional]
**boxplot_columns** | [**ChartBoxplotColumns**](ChartBoxplotColumns.md) | 预聚合箱线图五数概括列绑定（V2）。 / Column bindings for precomputed boxplot five-number summaries (V2). | [optional]
**source_column** | **str** | 桑基图起点节点列名（V2）。 / Source node column name for Sankey diagrams (V2). | [optional]
**target_column** | **str** | 桑基图终点节点列名（V2）。 / Target node column name for Sankey diagrams (V2). | [optional]
**funnel_sort** | **str** | 漏斗图阶段排序方式（NONE 保持查询顺序 / DESCENDING 降序，V2）。 / Stage sorting mode for funnel charts (NONE to preserve query order, or DESCENDING, V2). | [optional]

## Example

```python
from lingya_agents_sdk.models.chart_spec import ChartSpec

# TODO update the JSON string below
json = "{}"
# create an instance of ChartSpec from a JSON string
chart_spec_instance = ChartSpec.from_json(json)
# print the JSON string representation of the object
print(ChartSpec.to_json())

# convert the object into a dict
chart_spec_dict = chart_spec_instance.to_dict()
# create an instance of ChartSpec from a dict
chart_spec_from_dict = ChartSpec.from_dict(chart_spec_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



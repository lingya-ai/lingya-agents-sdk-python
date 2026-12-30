# ChartBoxplotColumns

ChartBoxplotColumns 的公开协议结构。 / Public contract for chart boxplot columns.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**min_column** | **str** | 预聚合箱线图最小值列名。 / Minimum value column name for precomputed boxplots. |
**q1_column** | **str** | 预聚合箱线图第一四分位数（Q1）列名。 / First quartile (Q1) column name for precomputed boxplots. |
**median_column** | **str** | 预聚合箱线图中位数列名。 / Median column name for precomputed boxplots. |
**q3_column** | **str** | 预聚合箱线图第三四分位数（Q3）列名。 / Third quartile (Q3) column name for precomputed boxplots. |
**max_column** | **str** | 预聚合箱线图最大值列名。 / Maximum value column name for precomputed boxplots. |

## Example

```python
from lingya_agents_sdk.models.chart_boxplot_columns import ChartBoxplotColumns

# TODO update the JSON string below
json = "{}"
# create an instance of ChartBoxplotColumns from a JSON string
chart_boxplot_columns_instance = ChartBoxplotColumns.from_json(json)
# print the JSON string representation of the object
print(ChartBoxplotColumns.to_json())

# convert the object into a dict
chart_boxplot_columns_dict = chart_boxplot_columns_instance.to_dict()
# create an instance of ChartBoxplotColumns from a dict
chart_boxplot_columns_from_dict = ChartBoxplotColumns.from_dict(chart_boxplot_columns_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



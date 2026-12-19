# EventUsage

EventUsage 的公开协议结构。 / Public contract for event usage.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**input_tokens** | **int** | 输入 Token 数 / input token count。 |
**output_tokens** | **int** | 输出 Token 数 / output token count。 |
**total_tokens** | **int** | 总 Token 数 / total token count。 | [readonly]
**prompt_tokens** | **int** | 输入 Token 数的兼容别名（过渡期双写）。 / Compatibility alias of inputTokens emitted during transition. | [optional]
**completion_tokens** | **int** | 输出 Token 数的兼容别名（过渡期双写）。 / Compatibility alias of outputTokens emitted during transition. | [optional]
**input_token_breakdown** | [**InputTokenBreakdown**](InputTokenBreakdown.md) | 字段 inputTokenBreakdown / input token breakdown field。 | [optional]
**reasoning_tokens** | **int** | 字段 reasoningTokens / reasoning tokens field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.event_usage import EventUsage

# TODO update the JSON string below
json = "{}"
# create an instance of EventUsage from a JSON string
event_usage_instance = EventUsage.from_json(json)
# print the JSON string representation of the object
print(EventUsage.to_json())

# convert the object into a dict
event_usage_dict = event_usage_instance.to_dict()
# create an instance of EventUsage from a dict
event_usage_from_dict = EventUsage.from_dict(event_usage_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



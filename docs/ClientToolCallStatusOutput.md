# ClientToolCallStatusOutput

ClientToolCallStatusOutput 的公开协议结构。 / Public contract for client tool call status output.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pending** | **bool** | 该调用是否仍在等待客户端提交结果。 / Whether this client-tool call is still awaiting a result. |
**call_id** | **str** | 字段 callId / call id field。 | [optional]
**tool_call_id** | **str** | 字段 toolCallId / tool call id field。 | [optional]
**tool_name** | **str** | 字段 toolName / tool name field。 | [optional]
**arguments** | **Dict[str, object]** | 挂起调用的参数对象；非挂起时为 null。 / Structured arguments of the pending call; null when no longer pending. | [optional]
**server_now** | **datetime** | 字段 serverNow / server now field。 | [optional]
**remaining_seconds** | **int** | 字段 remainingSeconds / remaining seconds field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.client_tool_call_status_output import ClientToolCallStatusOutput

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolCallStatusOutput from a JSON string
client_tool_call_status_output_instance = ClientToolCallStatusOutput.from_json(json)
# print the JSON string representation of the object
print(ClientToolCallStatusOutput.to_json())

# convert the object into a dict
client_tool_call_status_output_dict = client_tool_call_status_output_instance.to_dict()
# create an instance of ClientToolCallStatusOutput from a dict
client_tool_call_status_output_from_dict = ClientToolCallStatusOutput.from_dict(client_tool_call_status_output_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ClientToolResultInput

ClientToolResultInput 的公开协议结构。 / Public contract for client tool result input.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**call_id** | **str** | 由 tool-execution-awaiting-client-action 下发的调用标识。 / Call identifier issued by tool-execution-awaiting-client-action. |
**conversation_id** | **str** | 会话 ID，用于归属校验。 / Conversation ID for ownership verification. |
**message_id** | **str** | 消息 ID，用于归属校验。 / Message ID for ownership verification. |
**status** | **str** | 客户端执行结果状态。 / Client-side execution result status. |
**output** | **Dict[str, object]** | 客户端返回的结构化结果对象（序列化后不超过 32 KiB）。 / Structured result object returned by the client (at most 32 KiB serialized). | [optional]
**error_message** | **str** | 字段 errorMessage / error message field。 | [optional]
**updated_context** | [**ClientContextInput**](ClientContextInput.md) | 字段 updatedContext / updated context field。 | [optional]
**updated_tools** | [**List[ClientToolDefinitionInput]**](ClientToolDefinitionInput.md) | 可选的更新后客户端工具列表（如页面跳转后新路由挂载的表单工具，最多 20 个，总大小不超过 128 KiB），供同回合后续推理立即可用。 / Optional updated client-tool definitions (such as form tools mounted on a navigated route, at most 20 items and 128 KiB serialized) immediately available to subsequent reasoning in the same turn. | [optional]

## Example

```python
from lingya_agents_sdk.models.client_tool_result_input import ClientToolResultInput

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolResultInput from a JSON string
client_tool_result_input_instance = ClientToolResultInput.from_json(json)
# print the JSON string representation of the object
print(ClientToolResultInput.to_json())

# convert the object into a dict
client_tool_result_input_dict = client_tool_result_input_instance.to_dict()
# create an instance of ClientToolResultInput from a dict
client_tool_result_input_from_dict = ClientToolResultInput.from_dict(client_tool_result_input_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



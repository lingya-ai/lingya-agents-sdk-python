# ClientToolExecutionExtensionContent

ClientToolExecutionExtensionContent 的公开协议结构。 / Public contract for client tool execution extension content.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**call_id** | **str** | 字段 callId / call id field。 |
**tool_name** | **str** | 字段 toolName / tool name field。 |
**outcome** | **str** | 字段 outcome / outcome field。 |
**summary** | **str** | 字段 summary / summary field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.client_tool_execution_extension_content import ClientToolExecutionExtensionContent

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolExecutionExtensionContent from a JSON string
client_tool_execution_extension_content_instance = ClientToolExecutionExtensionContent.from_json(json)
# print the JSON string representation of the object
print(ClientToolExecutionExtensionContent.to_json())

# convert the object into a dict
client_tool_execution_extension_content_dict = client_tool_execution_extension_content_instance.to_dict()
# create an instance of ClientToolExecutionExtensionContent from a dict
client_tool_execution_extension_content_from_dict = ClientToolExecutionExtensionContent.from_dict(client_tool_execution_extension_content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



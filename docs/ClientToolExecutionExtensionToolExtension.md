# ClientToolExecutionExtensionToolExtension

ClientToolExecutionExtensionToolExtension 的公开协议结构。 / Public contract for client tool execution extension tool extension.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** | 扩展类别判别值 / extension category discriminator。 |
**content** | [**ClientToolExecutionExtensionContent**](ClientToolExecutionExtensionContent.md) | 与类别对应的强类型内容 / strongly typed content for the category。 |
**special_render** | **bool** | 是否使用独立视图渲染 / whether to use a dedicated view。 |

## Example

```python
from lingya_agents_sdk.models.client_tool_execution_extension_tool_extension import ClientToolExecutionExtensionToolExtension

# TODO update the JSON string below
json = "{}"
# create an instance of ClientToolExecutionExtensionToolExtension from a JSON string
client_tool_execution_extension_tool_extension_instance = ClientToolExecutionExtensionToolExtension.from_json(json)
# print the JSON string representation of the object
print(ClientToolExecutionExtensionToolExtension.to_json())

# convert the object into a dict
client_tool_execution_extension_tool_extension_dict = client_tool_execution_extension_tool_extension_instance.to_dict()
# create an instance of ClientToolExecutionExtensionToolExtension from a dict
client_tool_execution_extension_tool_extension_from_dict = ClientToolExecutionExtensionToolExtension.from_dict(client_tool_execution_extension_tool_extension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



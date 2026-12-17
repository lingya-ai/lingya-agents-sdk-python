# ConversationScheduleExtensionToolExtension

ConversationScheduleExtensionToolExtension 的公开协议结构。 / Public contract for conversation schedule extension tool extension.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**category** | **str** | 扩展类别判别值 / extension category discriminator。 |
**content** | [**ConversationScheduleExtensionContent**](ConversationScheduleExtensionContent.md) | 与类别对应的强类型内容 / strongly typed content for the category。 |
**special_render** | **bool** | 是否使用独立视图渲染 / whether to use a dedicated view。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_extension_tool_extension import ConversationScheduleExtensionToolExtension

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleExtensionToolExtension from a JSON string
conversation_schedule_extension_tool_extension_instance = ConversationScheduleExtensionToolExtension.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleExtensionToolExtension.to_json())

# convert the object into a dict
conversation_schedule_extension_tool_extension_dict = conversation_schedule_extension_tool_extension_instance.to_dict()
# create an instance of ConversationScheduleExtensionToolExtension from a dict
conversation_schedule_extension_tool_extension_from_dict = ConversationScheduleExtensionToolExtension.from_dict(conversation_schedule_extension_tool_extension_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ConversationScheduleExtensionContent

ConversationScheduleExtensionContent 的公开协议结构。 / Public contract for conversation schedule extension content.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**operation** | **str** | 字段 operation / operation field。 |
**schedule** | [**ConversationScheduleExtensionItem**](ConversationScheduleExtensionItem.md) | 字段 schedule / schedule field。 | [optional]
**schedules** | [**List[ConversationScheduleExtensionItem]**](ConversationScheduleExtensionItem.md) | 字段 schedules / schedules field。 |
**has_next** | **bool** | 字段 hasNext / has next field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_extension_content import ConversationScheduleExtensionContent

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleExtensionContent from a JSON string
conversation_schedule_extension_content_instance = ConversationScheduleExtensionContent.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleExtensionContent.to_json())

# convert the object into a dict
conversation_schedule_extension_content_dict = conversation_schedule_extension_content_instance.to_dict()
# create an instance of ConversationScheduleExtensionContent from a dict
conversation_schedule_extension_content_from_dict = ConversationScheduleExtensionContent.from_dict(conversation_schedule_extension_content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



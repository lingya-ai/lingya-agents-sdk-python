# ConversationScheduleFirePage

ConversationScheduleFirePage 的公开协议结构。 / Public contract for conversation schedule fire page.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**items** | [**List[ConversationScheduleFire]**](ConversationScheduleFire.md) | 字段 items / items field。 |
**page** | **int** | 分页信息 / page metadata。 |
**size** | **int** | 大小（字节）或分页容量 / byte size or page size。 |
**has_next** | **bool** | 字段 hasNext / has next field。 |

## Example

```python
from lingya_agents_sdk.models.conversation_schedule_fire_page import ConversationScheduleFirePage

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationScheduleFirePage from a JSON string
conversation_schedule_fire_page_instance = ConversationScheduleFirePage.from_json(json)
# print the JSON string representation of the object
print(ConversationScheduleFirePage.to_json())

# convert the object into a dict
conversation_schedule_fire_page_dict = conversation_schedule_fire_page_instance.to_dict()
# create an instance of ConversationScheduleFirePage from a dict
conversation_schedule_fire_page_from_dict = ConversationScheduleFirePage.from_dict(conversation_schedule_fire_page_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



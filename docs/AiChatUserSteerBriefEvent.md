# AiChatUserSteerBriefEvent

AiChatUserSteerBriefEvent 的公开协议结构。 / Public contract for ai chat user steer brief event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**steer_message_id** | **str** | 字段 steerMessageId / steer message id field。 |
**query** | **str** | 用户问题 / user query。 |
**attachments** | [**List[MediaAttachment]**](MediaAttachment.md) | 字段 attachments / attachments field。 | [optional]
**reference_conversations** | [**List[ConversationReference]**](ConversationReference.md) | 字段 referenceConversations / reference conversations field。 | [optional]
**image_edit_intents** | [**List[ImageEditIntent]**](ImageEditIntent.md) | 字段 imageEditIntents / image edit intents field。 | [optional]
**execution_type** | **str** | 字段 executionType / execution type field。 | [optional]
**created_time** | **datetime** | 创建时间 / creation time。 | [optional]

## Example

```python
from lingya_agents_sdk.models.ai_chat_user_steer_brief_event import AiChatUserSteerBriefEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AiChatUserSteerBriefEvent from a JSON string
ai_chat_user_steer_brief_event_instance = AiChatUserSteerBriefEvent.from_json(json)
# print the JSON string representation of the object
print(AiChatUserSteerBriefEvent.to_json())

# convert the object into a dict
ai_chat_user_steer_brief_event_dict = ai_chat_user_steer_brief_event_instance.to_dict()
# create an instance of AiChatUserSteerBriefEvent from a dict
ai_chat_user_steer_brief_event_from_dict = AiChatUserSteerBriefEvent.from_dict(ai_chat_user_steer_brief_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



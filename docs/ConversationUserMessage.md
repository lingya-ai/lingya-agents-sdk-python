# ConversationUserMessage

ConversationUserMessage 的公开协议结构。 / Public contract for conversation user message.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**text** | **str** | 字段 contentMd5 / content md5 field。 |
**multimodal_attachments** | [**List[MultimodalMediaAttachment]**](MultimodalMediaAttachment.md) | 字段 multimodalAttachments / multimodal attachments field。 | [optional]
**attachments** | [**List[MediaAttachment]**](MediaAttachment.md) | 字段 attachments / attachments field。 | [optional]
**execution_type** | **str** | 字段 executionType / execution type field。 |
**type** | **str** | 类型判别值 / type discriminator。 |
**reference_conversations** | [**List[ConversationReference]**](ConversationReference.md) | 字段 referenceConversations / reference conversations field。 | [optional]
**image_edit_intents** | [**List[ImageEditIntent]**](ImageEditIntent.md) | 字段 imageEditIntents / image edit intents field。 | [optional]
**metadata** | **Dict[str, object]** | 消息来源定义的动态 JSON 元数据。 / Dynamic JSON metadata defined by the message source. |

## Example

```python
from lingya_agents_sdk.models.conversation_user_message import ConversationUserMessage

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationUserMessage from a JSON string
conversation_user_message_instance = ConversationUserMessage.from_json(json)
# print the JSON string representation of the object
print(ConversationUserMessage.to_json())

# convert the object into a dict
conversation_user_message_dict = conversation_user_message_instance.to_dict()
# create an instance of ConversationUserMessage from a dict
conversation_user_message_from_dict = ConversationUserMessage.from_dict(conversation_user_message_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



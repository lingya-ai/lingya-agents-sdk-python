# AiChatAwaitingClientActionBriefEvent

AiChatAwaitingClientActionBriefEvent 的公开协议结构。 / Public contract for ai chat awaiting client action brief event.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**call_id** | **str** | 字段 callId / call id field。 |
**tool_call_id** | **str** | 字段 toolCallId / tool call id field。 |
**tool_name** | **str** | 字段 toolName / tool name field。 |
**arguments** | **Dict[str, object]** | 模型传入客户端工具的结构化参数对象。 / Structured JSON arguments passed by the model to the client tool. |
**server_now** | **datetime** | 字段 serverNow / server now field。 | [optional]
**timeout_seconds** | **int** | 字段 timeoutSeconds / timeout seconds field。 |

## Example

```python
from lingya_agents_sdk.models.ai_chat_awaiting_client_action_brief_event import AiChatAwaitingClientActionBriefEvent

# TODO update the JSON string below
json = "{}"
# create an instance of AiChatAwaitingClientActionBriefEvent from a JSON string
ai_chat_awaiting_client_action_brief_event_instance = AiChatAwaitingClientActionBriefEvent.from_json(json)
# print the JSON string representation of the object
print(AiChatAwaitingClientActionBriefEvent.to_json())

# convert the object into a dict
ai_chat_awaiting_client_action_brief_event_dict = ai_chat_awaiting_client_action_brief_event_instance.to_dict()
# create an instance of AiChatAwaitingClientActionBriefEvent from a dict
ai_chat_awaiting_client_action_brief_event_from_dict = AiChatAwaitingClientActionBriefEvent.from_dict(ai_chat_awaiting_client_action_brief_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



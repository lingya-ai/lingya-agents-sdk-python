# CollaborationChildConversation

CollaborationChildConversation 的公开协议结构。 / Public contract for collaboration child conversation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**child** | [**CollaborationChildSummary**](CollaborationChildSummary.md) | 字段 child / child field。 |
**messages** | [**ConversationMessagePage**](ConversationMessagePage.md) | 字段 messages / messages field。 |

## Example

```python
from lingya_agents_sdk.models.collaboration_child_conversation import CollaborationChildConversation

# TODO update the JSON string below
json = "{}"
# create an instance of CollaborationChildConversation from a JSON string
collaboration_child_conversation_instance = CollaborationChildConversation.from_json(json)
# print the JSON string representation of the object
print(CollaborationChildConversation.to_json())

# convert the object into a dict
collaboration_child_conversation_dict = collaboration_child_conversation_instance.to_dict()
# create an instance of CollaborationChildConversation from a dict
collaboration_child_conversation_from_dict = CollaborationChildConversation.from_dict(collaboration_child_conversation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



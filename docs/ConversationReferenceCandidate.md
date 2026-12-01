# ConversationReferenceCandidate

ConversationReferenceCandidate 的公开协议结构。 / Public contract for conversation reference candidate.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**conversation_id** | **str** | 会话 ID / conversation ID。 |
**title** | **str** | 标题 / title。 |
**message_count** | **int** | 字段 messageCount / message count field。 |
**last_update_time** | **datetime** | 最后更新时间 / last update time。 |

## Example

```python
from lingya_agents_sdk.models.conversation_reference_candidate import ConversationReferenceCandidate

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationReferenceCandidate from a JSON string
conversation_reference_candidate_instance = ConversationReferenceCandidate.from_json(json)
# print the JSON string representation of the object
print(ConversationReferenceCandidate.to_json())

# convert the object into a dict
conversation_reference_candidate_dict = conversation_reference_candidate_instance.to_dict()
# create an instance of ConversationReferenceCandidate from a dict
conversation_reference_candidate_from_dict = ConversationReferenceCandidate.from_dict(conversation_reference_candidate_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



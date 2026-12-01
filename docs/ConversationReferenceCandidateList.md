# ConversationReferenceCandidateList

ConversationReferenceCandidateList 的公开协议结构。 / Public contract for conversation reference candidate list.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**records** | [**List[ConversationReferenceCandidate]**](ConversationReferenceCandidate.md) | 记录列表 / records。 |

## Example

```python
from lingya_agents_sdk.models.conversation_reference_candidate_list import ConversationReferenceCandidateList

# TODO update the JSON string below
json = "{}"
# create an instance of ConversationReferenceCandidateList from a JSON string
conversation_reference_candidate_list_instance = ConversationReferenceCandidateList.from_json(json)
# print the JSON string representation of the object
print(ConversationReferenceCandidateList.to_json())

# convert the object into a dict
conversation_reference_candidate_list_dict = conversation_reference_candidate_list_instance.to_dict()
# create an instance of ConversationReferenceCandidateList from a dict
conversation_reference_candidate_list_from_dict = ConversationReferenceCandidateList.from_dict(conversation_reference_candidate_list_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# UnknownKnowledgeCitation

UnknownKnowledgeCitation 的公开协议结构。 / Public contract for unknown knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**raw_json** | **str** | 未识别对象的原始 JSON / raw JSON for an unrecognized object。 |

## Example

```python
from lingya_agents_sdk.models.unknown_knowledge_citation import UnknownKnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of UnknownKnowledgeCitation from a JSON string
unknown_knowledge_citation_instance = UnknownKnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(UnknownKnowledgeCitation.to_json())

# convert the object into a dict
unknown_knowledge_citation_dict = unknown_knowledge_citation_instance.to_dict()
# create an instance of UnknownKnowledgeCitation from a dict
unknown_knowledge_citation_from_dict = UnknownKnowledgeCitation.from_dict(unknown_knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ClaimKnowledgeCitation

ClaimKnowledgeCitation 的公开协议结构。 / Public contract for claim knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**claim_id** | **int** | 字段 claimId / claim id field。 |
**subject** | **str** | 字段 subject / subject field。 |
**predicate** | **str** | 字段 predicate / predicate field。 |
**value** | **str** | 字段 value / value field。 | [optional]
**reference_id** | **int** | 字段 referenceId / reference id field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.claim_knowledge_citation import ClaimKnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of ClaimKnowledgeCitation from a JSON string
claim_knowledge_citation_instance = ClaimKnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(ClaimKnowledgeCitation.to_json())

# convert the object into a dict
claim_knowledge_citation_dict = claim_knowledge_citation_instance.to_dict()
# create an instance of ClaimKnowledgeCitation from a dict
claim_knowledge_citation_from_dict = ClaimKnowledgeCitation.from_dict(claim_knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



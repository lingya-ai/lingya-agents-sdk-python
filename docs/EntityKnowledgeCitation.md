# EntityKnowledgeCitation

EntityKnowledgeCitation 的公开协议结构。 / Public contract for entity knowledge citation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**type** | **str** | 类型判别值 / type discriminator。 |
**entity_id** | **int** | 字段 entityId / entity id field。 |
**name** | **str** | 字段 name / name field。 |
**entity_type** | **str** | 字段 entityType / entity type field。 |
**description** | **str** | 可读说明 / human-readable description。 | [optional]
**reference_id** | **int** | 字段 referenceId / reference id field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.entity_knowledge_citation import EntityKnowledgeCitation

# TODO update the JSON string below
json = "{}"
# create an instance of EntityKnowledgeCitation from a JSON string
entity_knowledge_citation_instance = EntityKnowledgeCitation.from_json(json)
# print the JSON string representation of the object
print(EntityKnowledgeCitation.to_json())

# convert the object into a dict
entity_knowledge_citation_dict = entity_knowledge_citation_instance.to_dict()
# create an instance of EntityKnowledgeCitation from a dict
entity_knowledge_citation_from_dict = EntityKnowledgeCitation.from_dict(entity_knowledge_citation_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



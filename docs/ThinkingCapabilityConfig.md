# ThinkingCapabilityConfig

ThinkingCapabilityConfig 的公开协议结构。 / Public contract for thinking capability config.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**always_on** | **bool** | 字段 alwaysOn / always on field。 |
**supported_levels** | [**List[ThinkingLevel]**](ThinkingLevel.md) | 字段 supportedLevels / supported levels field。 |
**default_level** | [**ThinkingLevel**](ThinkingLevel.md) | 字段 defaultLevel / default level field。 | [optional]

## Example

```python
from lingya_agents_sdk.models.thinking_capability_config import ThinkingCapabilityConfig

# TODO update the JSON string below
json = "{}"
# create an instance of ThinkingCapabilityConfig from a JSON string
thinking_capability_config_instance = ThinkingCapabilityConfig.from_json(json)
# print the JSON string representation of the object
print(ThinkingCapabilityConfig.to_json())

# convert the object into a dict
thinking_capability_config_dict = thinking_capability_config_instance.to_dict()
# create an instance of ThinkingCapabilityConfig from a dict
thinking_capability_config_from_dict = ThinkingCapabilityConfig.from_dict(thinking_capability_config_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



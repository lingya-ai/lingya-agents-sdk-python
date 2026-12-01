# SpeechAudioProfile

SpeechAudioProfile 的公开协议结构。 / Public contract for speech audio profile.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | **str** | 字段 format / format field。 | [optional]
**channels** | **int** | 字段 channels / channels field。 | [optional]
**sample_rate_hz** | **int** | 字段 sampleRateHz / sample rate hz field。 | [optional]
**duration_millis** | **int** | 字段 durationMillis / duration millis field。 |
**size_bytes** | **int** | 实际文件大小（字节） / actual file size in bytes。 |

## Example

```python
from lingya_agents_sdk.models.speech_audio_profile import SpeechAudioProfile

# TODO update the JSON string below
json = "{}"
# create an instance of SpeechAudioProfile from a JSON string
speech_audio_profile_instance = SpeechAudioProfile.from_json(json)
# print the JSON string representation of the object
print(SpeechAudioProfile.to_json())

# convert the object into a dict
speech_audio_profile_dict = speech_audio_profile_instance.to_dict()
# create an instance of SpeechAudioProfile from a dict
speech_audio_profile_from_dict = SpeechAudioProfile.from_dict(speech_audio_profile_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



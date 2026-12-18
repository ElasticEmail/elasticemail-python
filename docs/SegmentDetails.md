# SegmentDetails

A segment: the account's contacts that match its rule.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The segment&#39;s name, unique among the account&#39;s lists and segments. | 
**rule** | **str** | The rule that selects the segment&#39;s contacts. The built-in segment &#39;All Contacts&#39; has the rule All, which selects every contact. | 

## Example

```python
from ElasticEmail.models.segment_details import SegmentDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SegmentDetails from a JSON string
segment_details_instance = SegmentDetails.from_json(json)
# print the JSON string representation of the object
print(SegmentDetails.to_json())

# convert the object into a dict
segment_details_dict = segment_details_instance.to_dict()
# create an instance of SegmentDetails from a dict
segment_details_from_dict = SegmentDetails.from_dict(segment_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



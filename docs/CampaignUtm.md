# CampaignUtm

UTM values added to links in campaign content.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**source** | **str** | UTM source value. | [optional] 
**medium** | **str** | UTM medium value. | [optional] 
**campaign** | **str** | UTM campaign value. | [optional] 
**content** | **str** | UTM content value. | [optional] 

## Example

```python
from ElasticEmail.models.campaign_utm import CampaignUtm

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignUtm from a JSON string
campaign_utm_instance = CampaignUtm.from_json(json)
# print the JSON string representation of the object
print(CampaignUtm.to_json())

# convert the object into a dict
campaign_utm_dict = campaign_utm_instance.to_dict()
# create an instance of CampaignUtm from a dict
campaign_utm_from_dict = CampaignUtm.from_dict(campaign_utm_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



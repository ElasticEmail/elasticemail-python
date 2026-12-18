# CampaignDetails

A campaign, including its recipients, content and delivery state.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The campaign&#39;s unique name. | 
**status** | [**CampaignStatus**](CampaignStatus.md) |  | 
**recipients** | [**CampaignRecipients**](CampaignRecipients.md) |  | 
**excluded_recipients** | [**CampaignRecipients**](CampaignRecipients.md) |  | [optional] 
**options** | [**CampaignOptions**](CampaignOptions.md) |  | 
**content** | [**List[CampaignContent]**](CampaignContent.md) | Email content variants. Multiple variants create a split campaign. | [optional] 

## Example

```python
from ElasticEmail.models.campaign_details import CampaignDetails

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignDetails from a JSON string
campaign_details_instance = CampaignDetails.from_json(json)
# print the JSON string representation of the object
print(CampaignDetails.to_json())

# convert the object into a dict
campaign_details_dict = campaign_details_instance.to_dict()
# create an instance of CampaignDetails from a dict
campaign_details_from_dict = CampaignDetails.from_dict(campaign_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



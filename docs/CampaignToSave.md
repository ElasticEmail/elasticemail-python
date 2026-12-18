# CampaignToSave

Complete definition used to create or replace a campaign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Campaign name. It is required when creating; on an update it must be omitted or equal the path name, because v5 does not rename campaigns. | [optional] 
**status** | [**CampaignStatus**](CampaignStatus.md) |  | 
**recipients** | [**CampaignRecipients**](CampaignRecipients.md) |  | 
**excluded_recipients** | [**CampaignRecipients**](CampaignRecipients.md) |  | [optional] 
**options** | [**CampaignOptions**](CampaignOptions.md) |  | [optional] 
**content** | [**List[CampaignContent]**](CampaignContent.md) | Email content variants. At least one item is required. | 

## Example

```python
from ElasticEmail.models.campaign_to_save import CampaignToSave

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignToSave from a JSON string
campaign_to_save_instance = CampaignToSave.from_json(json)
# print the JSON string representation of the object
print(CampaignToSave.to_json())

# convert the object into a dict
campaign_to_save_dict = campaign_to_save_instance.to_dict()
# create an instance of CampaignToSave from a dict
campaign_to_save_from_dict = CampaignToSave.from_dict(campaign_to_save_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



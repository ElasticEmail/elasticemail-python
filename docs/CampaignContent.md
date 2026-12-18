# CampaignContent

One email content variant of a campaign.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pool_name** | **str** | Account pool used to send this content, when one is selected. | [optional] 
**var_from** | **str** | Verified sender address, optionally with a display name. | 
**reply_to** | **str** | Reply-to address, optionally with a display name. | [optional] 
**subject** | **str** | Email subject line. | [optional] 
**template_name** | **str** | Existing template name to apply, when one is selected. | [optional] 
**attach_files** | **List[str]** | Previously uploaded files to include as attachments. | [optional] 
**utm** | [**CampaignUtm**](CampaignUtm.md) |  | [optional] 

## Example

```python
from ElasticEmail.models.campaign_content import CampaignContent

# TODO update the JSON string below
json = "{}"
# create an instance of CampaignContent from a JSON string
campaign_content_instance = CampaignContent.from_json(json)
# print the JSON string representation of the object
print(CampaignContent.to_json())

# convert the object into a dict
campaign_content_dict = campaign_content_instance.to_dict()
# create an instance of CampaignContent from a dict
campaign_content_from_dict = CampaignContent.from_dict(campaign_content_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



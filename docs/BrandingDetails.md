# BrandingDetails

Customer-visible branding configuration.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**payment_form_url** | **str** | URL form for payments. | [optional] 
**logo_url** | **str** | URL to your logo image. | [optional] 
**website** | **str** | HTTP address of your website. | [optional] 
**add_logo_to_sub_accounts_emails** | **bool** |  | [optional] 
**enable_private_branding** | **bool** | True: Turn on or off ability to send mails under your brand. Otherwise, false | [optional] 
**enable_private_branding_custom_header** | **bool** |  | [optional] 
**support_link** | **str** | Address to your support. | [optional] 
**private_branding_url** | **str** | Subdomain for your rebranded service | [optional] 
**private_branding_custom_header** | **str** |  | [optional] 

## Example

```python
from ElasticEmail.models.branding_details import BrandingDetails

# TODO update the JSON string below
json = "{}"
# create an instance of BrandingDetails from a JSON string
branding_details_instance = BrandingDetails.from_json(json)
# print the JSON string representation of the object
print(BrandingDetails.to_json())

# convert the object into a dict
branding_details_dict = branding_details_instance.to_dict()
# create an instance of BrandingDetails from a dict
branding_details_from_dict = BrandingDetails.from_dict(branding_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ProfileDetails

Contact and company profile of the account.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tax_code** | **str** | Tax identifier. Can be null when it has not been provided. | [optional] 
**first_name** | **str** | First name. | [optional] 
**last_name** | **str** | Last name. | [optional] 
**company** | **str** | Company name. | [optional] 
**address1** | **str** | First line of address. | [optional] 
**address2** | **str** | Second line of address. | [optional] 
**city** | **str** | City. | [optional] 
**state** | **str** | State or province. | [optional] 
**zip** | **str** | Zip/postal code. | [optional] 
**country_id** | **int** | Numeric ID of country. A file with the list of countries is available &lt;a href&#x3D;\&quot;http://api.elasticemail.com/public/countries\&quot;&gt;&lt;b&gt;here&lt;/b&gt;&lt;/a&gt; | [optional] 
**phone** | **str** | Phone number. Can be null when it has not been provided. | [optional] 
**email** | **str** | Proper email address. | [optional] 
**affiliate_link** | **str** | URL for affiliating. | [optional] 

## Example

```python
from ElasticEmail.models.profile_details import ProfileDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileDetails from a JSON string
profile_details_instance = ProfileDetails.from_json(json)
# print the JSON string representation of the object
print(ProfileDetails.to_json())

# convert the object into a dict
profile_details_dict = profile_details_instance.to_dict()
# create an instance of ProfileDetails from a dict
profile_details_from_dict = ProfileDetails.from_dict(profile_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)



# ElasticEmail.AccountsApi

All URIs are relative to *https://api.elasticemail.com/v4*

Method | HTTP request | Description
------------- | ------------- | -------------
[**accounts_get**](AccountsApi.md#accounts_get) | **GET** /accounts | Load Available Accounts


# **accounts_get**
> List[AccountSummary] accounts_get(limit=limit, offset=offset)

Load Available Accounts

Returns the authenticated account and, when permitted, its direct subaccounts. Required Access Level: ViewAccount

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.account_summary import AccountSummary
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v4
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v4"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: apikey
configuration.api_key['apikey'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['apikey'] = 'Bearer'

# Enter a context with an instance of the API client
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.AccountsApi(api_client)
    limit = 56 # int | Maximum number of accounts to return. Use 0 to return all accounts. Must not be negative. (optional)
    offset = 56 # int | Number of accounts to skip. Must not be negative. (optional)

    try:
        # Load Available Accounts
        api_response = api_instance.accounts_get(limit=limit, offset=offset)
        print("The response of AccountsApi->accounts_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountsApi->accounts_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Maximum number of accounts to return. Use 0 to return all accounts. Must not be negative. | [optional] 
 **offset** | **int**| Number of accounts to skip. Must not be negative. | [optional] 

### Return type

[**List[AccountSummary]**](AccountSummary.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Accounts available to the authenticated API key. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


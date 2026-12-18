# ElasticEmail.SuppressionsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**suppressions_bounces_get**](SuppressionsApi.md#suppressions_bounces_get) | **GET** /suppressions/bounces | List Bounced Suppressions
[**suppressions_bounces_import_post**](SuppressionsApi.md#suppressions_bounces_import_post) | **POST** /suppressions/bounces/import | Import Bounced Suppressions
[**suppressions_bounces_post**](SuppressionsApi.md#suppressions_bounces_post) | **POST** /suppressions/bounces | Add Bounced Suppressions
[**suppressions_by_email_delete**](SuppressionsApi.md#suppressions_by_email_delete) | **DELETE** /suppressions/{email} | Delete Suppression
[**suppressions_by_email_get**](SuppressionsApi.md#suppressions_by_email_get) | **GET** /suppressions/{email} | Get Suppression
[**suppressions_complaints_get**](SuppressionsApi.md#suppressions_complaints_get) | **GET** /suppressions/complaints | List Complaint Suppressions
[**suppressions_complaints_import_post**](SuppressionsApi.md#suppressions_complaints_import_post) | **POST** /suppressions/complaints/import | Import Complaint Suppressions
[**suppressions_complaints_post**](SuppressionsApi.md#suppressions_complaints_post) | **POST** /suppressions/complaints | Add Complaint Suppressions
[**suppressions_get**](SuppressionsApi.md#suppressions_get) | **GET** /suppressions | List Suppressions
[**suppressions_post**](SuppressionsApi.md#suppressions_post) | **POST** /suppressions | Add Suppressions
[**suppressions_unsubscribes_get**](SuppressionsApi.md#suppressions_unsubscribes_get) | **GET** /suppressions/unsubscribes | List Unsubscribed Suppressions
[**suppressions_unsubscribes_import_post**](SuppressionsApi.md#suppressions_unsubscribes_import_post) | **POST** /suppressions/unsubscribes/import | Import Unsubscribed Suppressions
[**suppressions_unsubscribes_post**](SuppressionsApi.md#suppressions_unsubscribes_post) | **POST** /suppressions/unsubscribes | Add Unsubscribed Suppressions


# **suppressions_bounces_get**
> SuppressionListApi5Envelope suppressions_bounces_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Bounced Suppressions

Returns recipients whose delivery permanently bounced. Required Access Level: ViewContacts, ViewSuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_list_api5_envelope import SuppressionListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    search = 'search_example' # str | Optional text in the recipient address. (optional)
    limit = 50 # int | How many suppressions to return. (optional) (default to 50)
    offset = 0 # int | How many suppressions to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Bounced Suppressions
        api_response = api_instance.suppressions_bounces_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_bounces_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_bounces_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Optional text in the recipient address. | [optional] 
 **limit** | **int**| How many suppressions to return. | [optional] [default to 50]
 **offset** | **int**| How many suppressions to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionListApi5Envelope**](SuppressionListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_bounces_import_post**
> SuppressionImportApi5Envelope suppressions_bounces_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Import Bounced Suppressions

Imports a file of recipients whose delivery permanently bounced. Send the file as the raw request body. Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_import_api5_envelope import SuppressionImportApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    body = None # bytes | Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body.
    content_disposition = 'content_disposition_example' # str | The file's name, as attachment; filename=\"name.ext\" (or filename*= for a non-ASCII name). (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Import Bounced Suppressions
        api_response = api_instance.suppressions_bounces_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_bounces_import_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_bounces_import_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**| Send the file&#39;s raw bytes as the whole body, not JSON or multipart, with the file&#39;s own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation&#39;s other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body. | 
 **content_disposition** | **str**| The file&#39;s name, as attachment; filename&#x3D;\&quot;name.ext\&quot; (or filename*&#x3D; for a non-ASCII name). | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionImportApi5Envelope**](SuppressionImportApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_bounces_post**
> SuppressionsAddedApi5Envelope suppressions_bounces_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Bounced Suppressions

Suppresses up to 1,000 recipients whose delivery permanently bounced. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.emails_to_suppress import EmailsToSuppress
from ElasticEmail.models.suppressions_added_api5_envelope import SuppressionsAddedApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    emails_to_suppress = ElasticEmail.EmailsToSuppress() # EmailsToSuppress | Addresses to suppress.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Bounced Suppressions
        api_response = api_instance.suppressions_bounces_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_bounces_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_bounces_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **emails_to_suppress** | [**EmailsToSuppress**](EmailsToSuppress.md)| Addresses to suppress. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionsAddedApi5Envelope**](SuppressionsAddedApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_by_email_delete**
> SuppressionApi5Envelope suppressions_by_email_delete(email, human_approved=human_approved, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete Suppression

Removes one suppressed recipient after the caller confirms a person has approved removal for its particular reason. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_api5_envelope import SuppressionApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    email = 'email_example' # str | Suppressed email address to remove.
    human_approved = False # bool | Set to true only after a person has approved removal after inspecting the suppression. This confirmation is not independently verifiable by the API. (optional) (default to False)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete Suppression
        api_response = api_instance.suppressions_by_email_delete(email, human_approved=human_approved, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_by_email_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_by_email_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Suppressed email address to remove. | 
 **human_approved** | **bool**| Set to true only after a person has approved removal after inspecting the suppression. This confirmation is not independently verifiable by the API. | [optional] [default to False]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionApi5Envelope**](SuppressionApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_by_email_get**
> SuppressionApi5Envelope suppressions_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Suppression

Returns why one recipient is suppressed and whether a person may decide to remove it. Required Access Level: ViewContacts, ViewSuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_api5_envelope import SuppressionApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    email = 'email_example' # str | Suppressed email address.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Suppression
        api_response = api_instance.suppressions_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_by_email_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_by_email_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Suppressed email address. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionApi5Envelope**](SuppressionApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_complaints_get**
> SuppressionListApi5Envelope suppressions_complaints_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Complaint Suppressions

Returns recipients who reported email as spam or abuse. Required Access Level: ViewContacts, ViewSuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_list_api5_envelope import SuppressionListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    search = 'search_example' # str | Optional text in the recipient address. (optional)
    limit = 50 # int | How many suppressions to return. (optional) (default to 50)
    offset = 0 # int | How many suppressions to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Complaint Suppressions
        api_response = api_instance.suppressions_complaints_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_complaints_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_complaints_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Optional text in the recipient address. | [optional] 
 **limit** | **int**| How many suppressions to return. | [optional] [default to 50]
 **offset** | **int**| How many suppressions to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionListApi5Envelope**](SuppressionListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_complaints_import_post**
> SuppressionImportApi5Envelope suppressions_complaints_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Import Complaint Suppressions

Imports a file of recipients who reported email as spam or abuse. Send the file as the raw request body. Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_import_api5_envelope import SuppressionImportApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    body = None # bytes | Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body.
    content_disposition = 'content_disposition_example' # str | The file's name, as attachment; filename=\"name.ext\" (or filename*= for a non-ASCII name). (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Import Complaint Suppressions
        api_response = api_instance.suppressions_complaints_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_complaints_import_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_complaints_import_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**| Send the file&#39;s raw bytes as the whole body, not JSON or multipart, with the file&#39;s own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation&#39;s other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body. | 
 **content_disposition** | **str**| The file&#39;s name, as attachment; filename&#x3D;\&quot;name.ext\&quot; (or filename*&#x3D; for a non-ASCII name). | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionImportApi5Envelope**](SuppressionImportApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_complaints_post**
> SuppressionsAddedApi5Envelope suppressions_complaints_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Complaint Suppressions

Suppresses up to 1,000 recipients who reported email as spam or abuse. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.emails_to_suppress import EmailsToSuppress
from ElasticEmail.models.suppressions_added_api5_envelope import SuppressionsAddedApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    emails_to_suppress = ElasticEmail.EmailsToSuppress() # EmailsToSuppress | Addresses to suppress.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Complaint Suppressions
        api_response = api_instance.suppressions_complaints_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_complaints_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_complaints_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **emails_to_suppress** | [**EmailsToSuppress**](EmailsToSuppress.md)| Addresses to suppress. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionsAddedApi5Envelope**](SuppressionsAddedApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_get**
> SuppressionListApi5Envelope suppressions_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Suppressions

Returns suppressed recipients on the account, regardless of their suppression reason. Required Access Level: ViewContacts, ViewSuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_list_api5_envelope import SuppressionListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    limit = 50 # int | How many suppressions to return. (optional) (default to 50)
    offset = 0 # int | How many suppressions to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Suppressions
        api_response = api_instance.suppressions_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| How many suppressions to return. | [optional] [default to 50]
 **offset** | **int**| How many suppressions to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionListApi5Envelope**](SuppressionListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_post**
> SuppressionsAddedApi5Envelope suppressions_post(suppressions_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Suppressions

Suppresses up to 1,000 recipients for one specified reason. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppressions_added_api5_envelope import SuppressionsAddedApi5Envelope
from ElasticEmail.models.suppressions_to_add import SuppressionsToAdd
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    suppressions_to_add = ElasticEmail.SuppressionsToAdd() # SuppressionsToAdd | Addresses and the reason to suppress them.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Suppressions
        api_response = api_instance.suppressions_post(suppressions_to_add, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **suppressions_to_add** | [**SuppressionsToAdd**](SuppressionsToAdd.md)| Addresses and the reason to suppress them. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionsAddedApi5Envelope**](SuppressionsAddedApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_unsubscribes_get**
> SuppressionListApi5Envelope suppressions_unsubscribes_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Unsubscribed Suppressions

Returns recipients who opted out of email. Required Access Level: ViewContacts, ViewSuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_list_api5_envelope import SuppressionListApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    search = 'search_example' # str | Optional text in the recipient address. (optional)
    limit = 50 # int | How many suppressions to return. (optional) (default to 50)
    offset = 0 # int | How many suppressions to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Unsubscribed Suppressions
        api_response = api_instance.suppressions_unsubscribes_get(search=search, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_unsubscribes_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_unsubscribes_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **search** | **str**| Optional text in the recipient address. | [optional] 
 **limit** | **int**| How many suppressions to return. | [optional] [default to 50]
 **offset** | **int**| How many suppressions to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionListApi5Envelope**](SuppressionListApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | OK |  -  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_unsubscribes_import_post**
> SuppressionImportApi5Envelope suppressions_unsubscribes_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Import Unsubscribed Suppressions

Imports a file of recipients who opted out of email. Send the file as the raw request body. Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.suppression_import_api5_envelope import SuppressionImportApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    body = None # bytes | Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body.
    content_disposition = 'content_disposition_example' # str | The file's name, as attachment; filename=\"name.ext\" (or filename*= for a non-ASCII name). (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Import Unsubscribed Suppressions
        api_response = api_instance.suppressions_unsubscribes_import_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_unsubscribes_import_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_unsubscribes_import_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**| Send the file&#39;s raw bytes as the whole body, not JSON or multipart, with the file&#39;s own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation&#39;s other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. File to import, sent as the whole body. | 
 **content_disposition** | **str**| The file&#39;s name, as attachment; filename&#x3D;\&quot;name.ext\&quot; (or filename*&#x3D; for a non-ASCII name). | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionImportApi5Envelope**](SuppressionImportApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **suppressions_unsubscribes_post**
> SuppressionsAddedApi5Envelope suppressions_unsubscribes_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Add Unsubscribed Suppressions

Suppresses up to 1,000 recipients who opted out of email. Required Access Level: ModifyContacts, ModifySuppressions

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.emails_to_suppress import EmailsToSuppress
from ElasticEmail.models.suppressions_added_api5_envelope import SuppressionsAddedApi5Envelope
from ElasticEmail.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
# See configuration.py for a list of all supported configuration parameters.
configuration = ElasticEmail.Configuration(
    host = "https://api.elasticemail.com/v5"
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
    api_instance = ElasticEmail.SuppressionsApi(api_client)
    emails_to_suppress = ElasticEmail.EmailsToSuppress() # EmailsToSuppress | Addresses to suppress.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Add Unsubscribed Suppressions
        api_response = api_instance.suppressions_unsubscribes_post(emails_to_suppress, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of SuppressionsApi->suppressions_unsubscribes_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling SuppressionsApi->suppressions_unsubscribes_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **emails_to_suppress** | [**EmailsToSuppress**](EmailsToSuppress.md)| Addresses to suppress. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**SuppressionsAddedApi5Envelope**](SuppressionsAddedApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/json
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)


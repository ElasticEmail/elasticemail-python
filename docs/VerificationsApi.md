# ElasticEmail.VerificationsApi

All URIs are relative to *https://api.elasticemail.com/v5*

Method | HTTP request | Description
------------- | ------------- | -------------
[**verifications_by_email_delete**](VerificationsApi.md#verifications_by_email_delete) | **DELETE** /verifications/{email} | Delete Email Verification
[**verifications_by_email_get**](VerificationsApi.md#verifications_by_email_get) | **GET** /verifications/{email} | Get Email Verification
[**verifications_by_email_post**](VerificationsApi.md#verifications_by_email_post) | **POST** /verifications/{email} | Verify Email
[**verifications_files_by_id_delete**](VerificationsApi.md#verifications_files_by_id_delete) | **DELETE** /verifications/files/{id} | Delete Verification File
[**verifications_files_by_id_download_get**](VerificationsApi.md#verifications_files_by_id_download_get) | **GET** /verifications/files/{id}/download | Get Verification File Download
[**verifications_files_by_id_get**](VerificationsApi.md#verifications_files_by_id_get) | **GET** /verifications/files/{id} | Get Verification File
[**verifications_files_by_id_results_get**](VerificationsApi.md#verifications_files_by_id_results_get) | **GET** /verifications/files/{id}/results | List Verification File Results
[**verifications_files_by_id_start_post**](VerificationsApi.md#verifications_files_by_id_start_post) | **POST** /verifications/files/{id}/start | Start Verification File
[**verifications_files_get**](VerificationsApi.md#verifications_files_get) | **GET** /verifications/files | List Verification Files
[**verifications_files_post**](VerificationsApi.md#verifications_files_post) | **POST** /verifications/files | Upload Verification File
[**verifications_get**](VerificationsApi.md#verifications_get) | **GET** /verifications | List Email Verifications


# **verifications_by_email_delete**
> EmailVerificationApi5Envelope verifications_by_email_delete(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete Email Verification

Permanently deletes the recorded result for one email address. Required Access Level: VerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_verification_api5_envelope import EmailVerificationApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    email = 'email_example' # str | Email address whose result to delete.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete Email Verification
        api_response = api_instance.verifications_by_email_delete(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_by_email_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_by_email_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Email address whose result to delete. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailVerificationApi5Envelope**](EmailVerificationApi5Envelope.md)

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

# **verifications_by_email_get**
> EmailVerificationApi5Envelope verifications_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Email Verification

Returns the recorded result for one email address. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_verification_api5_envelope import EmailVerificationApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    email = 'email_example' # str | Email address whose result to return.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Email Verification
        api_response = api_instance.verifications_by_email_get(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_by_email_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_by_email_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Email address whose result to return. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailVerificationApi5Envelope**](EmailVerificationApi5Envelope.md)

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

# **verifications_by_email_post**
> EmailVerificationApi5Envelope verifications_by_email_post(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Verify Email

Verifies one email address immediately and records its result for later retrieval. Required Access Level: VerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_verification_api5_envelope import EmailVerificationApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    email = 'email_example' # str | Email address to verify.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Verify Email
        api_response = api_instance.verifications_by_email_post(email, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_by_email_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_by_email_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **email** | **str**| Email address to verify. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailVerificationApi5Envelope**](EmailVerificationApi5Envelope.md)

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

# **verifications_files_by_id_delete**
> VerificationFileApi5Envelope verifications_files_by_id_delete(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Delete Verification File

Permanently deletes an uploaded verification file and its results. Required Access Level: VerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_api5_envelope import VerificationFileApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    id = 'id_example' # str | Verification file identifier.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Delete Verification File
        api_response = api_instance.verifications_files_by_id_delete(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_by_id_delete:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_by_id_delete: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Verification file identifier. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileApi5Envelope**](VerificationFileApi5Envelope.md)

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

# **verifications_files_by_id_download_get**
> VerificationFileDownloadApi5Envelope verifications_files_by_id_download_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Verification File Download

Returns the direct ZIP download URL for a completed verification file. This preserves the v5 JSON envelope while the result itself stays binary. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_download_api5_envelope import VerificationFileDownloadApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    id = 'id_example' # str | Completed verification file identifier.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Verification File Download
        api_response = api_instance.verifications_files_by_id_download_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_by_id_download_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_by_id_download_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Completed verification file identifier. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileDownloadApi5Envelope**](VerificationFileDownloadApi5Envelope.md)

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

# **verifications_files_by_id_get**
> VerificationFileApi5Envelope verifications_files_by_id_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Get Verification File

Returns a verification file's state. While it is processing, follow poll; when complete, follow the results or download step. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_api5_envelope import VerificationFileApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    id = 'id_example' # str | Verification file identifier.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Get Verification File
        api_response = api_instance.verifications_files_by_id_get(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_by_id_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_by_id_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Verification file identifier. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileApi5Envelope**](VerificationFileApi5Envelope.md)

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

# **verifications_files_by_id_results_get**
> EmailVerificationListApi5Envelope verifications_files_by_id_results_get(id, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Verification File Results

Returns a page of verified addresses from a completed verification file. When the file is still processing, follow poll on the empty page. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_verification_list_api5_envelope import EmailVerificationListApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    id = 'id_example' # str | Verification file identifier.
    limit = 50 # int | Maximum number of result rows to return. (optional) (default to 50)
    offset = 0 # int | Number of result rows to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Verification File Results
        api_response = api_instance.verifications_files_by_id_results_get(id, limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_by_id_results_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_by_id_results_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Verification file identifier. | 
 **limit** | **int**| Maximum number of result rows to return. | [optional] [default to 50]
 **offset** | **int**| Number of result rows to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailVerificationListApi5Envelope**](EmailVerificationListApi5Envelope.md)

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

# **verifications_files_by_id_start_post**
> VerificationFileStartApi5Envelope verifications_files_by_id_start_post(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Start Verification File

Starts asynchronous verification of an uploaded file. This consumes verification credits; follow poll until the file completes. Required Access Level: VerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_start_api5_envelope import VerificationFileStartApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    id = 'id_example' # str | Verification file identifier.
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Start Verification File
        api_response = api_instance.verifications_files_by_id_start_post(id, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_by_id_start_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_by_id_start_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **id** | **str**| Verification file identifier. | 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileStartApi5Envelope**](VerificationFileStartApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**202** | Accepted |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **verifications_files_get**
> VerificationFileListApi5Envelope verifications_files_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Verification Files

Returns a page of uploaded verification files. Follow the page.next operation when page.has_more is true. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_list_api5_envelope import VerificationFileListApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    limit = 50 # int | Maximum number of files to return. (optional) (default to 50)
    offset = 0 # int | Number of files to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Verification Files
        api_response = api_instance.verifications_files_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Maximum number of files to return. | [optional] [default to 50]
 **offset** | **int**| Number of files to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileListApi5Envelope**](VerificationFileListApi5Envelope.md)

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

# **verifications_files_post**
> VerificationFileApi5Envelope verifications_files_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

Upload Verification File

Uploads a CSV file with an email or e-mail column. Send the file's raw bytes as the whole request body, then follow the start step. Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. Required Access Level: VerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.verification_file_api5_envelope import VerificationFileApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    body = None # bytes | Send the file's raw bytes as the whole body, not JSON or multipart, with the file's own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation's other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. CSV file sent as the raw request body.
    content_disposition = 'content_disposition_example' # str | The file's name, as attachment; filename=\"name.ext\" (or filename*= for a non-ASCII name). (optional)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # Upload Verification File
        api_response = api_instance.verifications_files_post(body, content_disposition=content_disposition, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_files_post:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_files_post: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **body** | **bytes**| Send the file&#39;s raw bytes as the whole body, not JSON or multipart, with the file&#39;s own Content-Type (such as application/pdf, or application/octet-stream) and its name in a Content-Disposition header; give the operation&#39;s other values as query parameters. A file that is itself JSON goes as application/octet-stream, since a JSON body is taken for a mistake, such as base64 in JSON. CSV file sent as the raw request body. | 
 **content_disposition** | **str**| The file&#39;s name, as attachment; filename&#x3D;\&quot;name.ext\&quot; (or filename*&#x3D; for a non-ASCII name). | [optional] 
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**VerificationFileApi5Envelope**](VerificationFileApi5Envelope.md)

### Authorization

[apikey](../README.md#apikey)

### HTTP request headers

 - **Content-Type**: application/octet-stream
 - **Accept**: application/json, application/problem+json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**201** | Created |  * Location -  <br>  |
**0** | The call could not be completed. See &#x60;code&#x60; for the reason and &#x60;type&#x60; for its documentation. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **verifications_get**
> EmailVerificationListApi5Envelope verifications_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)

List Email Verifications

Returns a page of the account's recorded single-email verification results. Required Access Level: ViewVerifyEmails

### Example

* Api Key Authentication (apikey):

```python
import ElasticEmail
from ElasticEmail.models.email_verification_list_api5_envelope import EmailVerificationListApi5Envelope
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
    api_instance = ElasticEmail.VerificationsApi(api_client)
    limit = 50 # int | Maximum number of results to return. (optional) (default to 50)
    offset = 0 # int | Number of results to skip. (optional) (default to 0)
    x_elastic_email_impersonate_as = 'x_elastic_email_impersonate_as_example' # str | Email of a sub-account of the API key's account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key's own account. (optional)

    try:
        # List Email Verifications
        api_response = api_instance.verifications_get(limit=limit, offset=offset, x_elastic_email_impersonate_as=x_elastic_email_impersonate_as)
        print("The response of VerificationsApi->verifications_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VerificationsApi->verifications_get: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **limit** | **int**| Maximum number of results to return. | [optional] [default to 50]
 **offset** | **int**| Number of results to skip. | [optional] [default to 0]
 **x_elastic_email_impersonate_as** | **str**| Email of a sub-account of the API key&#39;s account. The call then acts on that sub-account, as if made with its own key: for example, an email is sent from the sub-account. Leave it out to act on the key&#39;s own account. | [optional] 

### Return type

[**EmailVerificationListApi5Envelope**](EmailVerificationListApi5Envelope.md)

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


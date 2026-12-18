import os
import sys
from datetime import datetime
import ElasticEmail

# Defining the host is optional and defaults to https://api.elasticemail.com/v5
configuration = ElasticEmail.Configuration()

# Read the API key from the ELASTICEMAIL_API_KEY environment variable
api_key = os.environ.get('ELASTICEMAIL_API_KEY')
if not api_key:
    sys.exit('Set the ELASTICEMAIL_API_KEY environment variable to your Elastic Email API key.')
configuration.api_key['apikey'] = api_key

"""
Load statistics
Example api call that loads basic statistics.
"""
with ElasticEmail.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = ElasticEmail.StatisticsApi(api_client)
    
    _from = datetime(2026,11,1,00,00,00)  # datetime | Starting date for search in YYYY-MM-DDThh:mm:ss format.
    to = datetime(2026,11,30,00,00,00)  # datetime | Ending date for search in YYYY-MM-DDThh:mm:ss format. (optional)

    try:
        # Load Statistics
        api_response = api_instance.statistics_get(var_from=_from, to=to)
        print("Statistics from 2026-11-01 to 2026-11-30")
        print(f"Recipients: {api_response.data.recipients}")
        print(f"Delivered: {api_response.data.delivered}")
        print(f"Opened: {api_response.data.opened}")
        print(f"Clicked: {api_response.data.clicked}")
        print(f"Bounced: {api_response.data.bounced}")
        print(f"Unsubscribed: {api_response.data.unsubscribed}")
    except ElasticEmail.ApiException as e:
        print("Exception when calling StatisticsApi->statistics_get: %s %s\n" % (e.status, getattr(e.data, "code", e.body)))

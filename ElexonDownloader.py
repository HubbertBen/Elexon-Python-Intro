import requests
from requests.adapters import HTTPAdapter
import ElexonAPIError
from urllib3.util import Retry

class ElexonDownloader:
    BASE_URL = 'https://data.elexon.co.uk/bmrs/api/v1/'
    retry_policy = Retry(total=10, allowed_methods=['GET'], status_forcelist=ElexonAPIError.retry_statuses)

    def __init__(self):
        self.session = requests.Session()
        self.session.mount(self.BASE_URL, HTTPAdapter(max_retries=self.retry_policy))

    def __repr__(self):
        return f'ElexonDownloader for {self.full_url}'

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_tb):
        self.session.close()


    def get_data(self, request_url, args={}):
        self.full_url = self.BASE_URL + request_url
        args = self.check_args_and_add_defaults(args)
        response = self.request_data_from_session(args)
        output = self.get_data_from_response(response, args)
        return output
    
    def check_args_and_add_defaults(self, args):
        self.check_args_is_a_dict(args)
        if 'format' not in args:
            args['format'] = 'json'
        return args

    def request_data_from_session(self, args):
        try:
            response = self.session.get(self.full_url, params=args, timeout=1)
            response.raise_for_status()
        except requests.exceptions.HTTPError as exc:
            self.error_handle(exc)
        return response

    def get_data_from_response(self, response, args):
        # TODO: do different things depending on args['format']
        return response.json()

    def check_args_is_a_dict(self, args):
        if not isinstance(args, dict):
            raise TypeError(f'Args must be a dict, was given a {type(args)}.')

    def error_handle(self, exc):
        response_code = exc.response.status_code
        if response_code == ElexonAPIError.QUERY_PARAMETERS_ERROR_CODE:
            raise ElexonAPIError.ElexonAPIError("HTTP Request returned Error with query parameters.") from exc
        if response_code in ElexonAPIError.retry_statuses:
            raise ElexonAPIError.ElexonAPIError(f"Retried 10 times, but each failed. Met with {response_code} the final time.") from exc

import pandas as pd
if __name__ == '__main__':
    ed = ElexonDownloader()
    json = ed.get_data('datasets/MID', args={'from':'2026-01-01T00:00Z', 'to':'2026-01-03T23:59Z'})

    print(pd.DataFrame.from_records(json['data']))
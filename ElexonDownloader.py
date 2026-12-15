import requests

class ElexonDownloader:
    BASE_URL = 'https://data.elexon.co.uk/bmrs/api/v1/'
    def __init__(self, request_url: str):
        self.session = requests.session()
        self.full_url = self.BASE_URL + request_url
    def __repr__(self):
        return f'ElexonDownloader for {self.full_url}'
    def __exit__(self):
        self.session.close()

    def get_data(self, args):
        response = self.request_data_from_session(args)
        self.check_status_code(response)
        return response.json()
    
    def check_status_code(self, response):
        status_code = response.status_code
        if status_code != 200:
            raise Exception('Failed to get data, returned code {status_code}.')
    
    def request_data_from_session(self, args):
        args = self.check_args(args)
        return self.session.get(self.full_url, args)
    
    def check_args(self, args):
        self.check_args_is_a_dict(args)
        if not 'format' in args:
            args['format'] = 'json'
        return args

    def check_args_is_a_dict(self, args):
        if not isinstance(args, dict):
            raise TypeError(f'Args must be a dict, was given a {type(args)}.')

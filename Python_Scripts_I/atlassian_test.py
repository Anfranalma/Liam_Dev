from atlassian import Confluence 

confluence = Confluence(url = 'https://fondaction.atlassian.net/wiki/spaces/SQU/pages/2406940718/To+Do+List',username = 'angel.albanez@fondaction.com', password = 'Montreal012024!')

data = confluence.get_all_pages_from_space('pages',start=0,limit=500,status=None, expand=None,content_type='page')
print(data)
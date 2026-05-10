import aiohttp
import asyncio
import time

def load_urls(path:str) -> list[str] :  
    with open(path) as f:
        urls =  [line.strip() for line in f if line.strip()]
        return urls 
    

async def check_url(session,url:str)  :
    start = time.time()
    try :
        async with session.get(url) as response:
            end = time.time()
            return  {'url': url,
                    'status_code' : response.status,
                    'response_time' : round(end - start,2),
                    'success' : True}
    except Exception as error :
        end = time.time()
        return {'url': url,
                    'status_code' : None,
                    'response_time' : round(end - start,2),
                    'success' : False,
                    'error' : str(error)}

async def main():  
    urls = load_urls('urls.txt')

    timeout = aiohttp.ClientTimeout(total=3)

    async with aiohttp.ClientSession(timeout=timeout) as session:
        
        results = await asyncio.gather(*(check_url(session,url) for url in urls))
    for result in results:
        if result['success'] :
            print(f" {result['url']} | {result['status_code']}  | {result['response_time']}s ")

        else :
            print(f" {result['url']} | ERROR: {result['error']} | {result['response_time']}s ")

asyncio.run(main())





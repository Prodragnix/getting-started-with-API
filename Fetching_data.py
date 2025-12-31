import requests
def get_random_joke():
    #Fetch a random joke from the official Joke API
    url='https://official-joke-api.appspot.com/random_joke'
    response=requests.get(url)
    if response.status_code==200:
        #One line to print the JSON response
        print(f'Full JSON response: {response.json()}')
        joke_data=response.json()
        return f'{joke_data['setup']}-{joke_data['punchline']}'
    else:
        return 'failed to retrieve joke...'
def main():
    print('Welcome to the random joke genterator!')
    while True:
        user_input=input('Press ENTER to get a new joke r type q,exit to quit!').strip().lower()
        if user_input in ('q','exit'):
            print('Goodbye!')
            break
        joke=get_random_joke()
        print(joke)
if __name__ == '__main__':
    main()
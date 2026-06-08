currency = {
    'crypto':['BTC','ETH','SOL','BNB','USDT','USDC'],
    'forex':['USD','GBP','AUD','EUR','CAD']

    }

prices = {
    'crypto buy price': 1450,
    'crpyto sell price': 1350,
    'usd buy price': 1450,
    'usd sell price': 1350,
    'gbp buy price': 1811,
    'gbp sell price': 1711,
    'cad buy price': 975,
    'cad sell price': 875,
    'aud buy price': 959,
    'aud sell price': 859,
    'eur buy price': 1569,
    'eur sell price': 1469,
    
}

def greetings():
    print('What is your name?')
    name = str(input('NAME: '))
    name = name.upper()
    print(f'Hello {name} WELCOME TO NOVA EXCHANGE\n')
    if name == '':
        greetings()

def menu():
    print('Are you buying or selling?')
    print('Buy or Sell')
    answer = input('What would you like: ')
    answer = answer.upper()
    if answer == 'BUY':
        print('crypto or forex')

        reply = input('choice: ')
        reply = reply.upper()
        if reply == "CRYPTO":
            print('which blockchain?')
            for i in currency['crypto']:
                print(i)

            a = input('answer: ')
            a = a.upper()
            if a in currency['crypto']:
                print('How much worth in USD?: ')
                b = int(input('quantity: '))
                print(f'your total is N{b * prices["crypto buy price"]}')


        elif reply == 'FOREX':
            print('which of the currencies?')
            for i in currency['forex']:
                print(i)

            c = input('answer: ')
            c = c.upper()
            if c in currency['forex']:
                print('How much worth in USD?: ')
                d = int(input('quantity: '))
                if c == 'USD':
                    print(f'Your total is N{d * prices["usd buy price"]}')
                elif c == 'GBP':
                    print(f'Your total is N{d * prices["gbp buy price"]}')
                elif c == 'AUD':
                    print(f'Your total is N{d * prices["aud buy price"]}')
                elif c == 'EUR':
                    print(f'Your total is N{d * prices["eur buy price"]}')
                elif c == 'CAD':
                    print(f'Your total is N{d * prices["cad buy price"]}')




    elif answer == 'SELL':
        print('crypto or forex')

        reply = input('choice: ')
        reply = reply.upper()
        if reply == "CRYPTO":
            print('which blockchain?')
            for i in currency['crypto']:
                print(i)

            e = input('answer: ')
            e = e.upper()
            if e in currency['crypto']:
                print('How much worth in USD?: ')
                f = int(input('quantity: '))
                print(f'your total is N{f * prices["crpyto sell price"]}')


        elif reply == 'FOREX':
            print('which of the currencies?')
            for i in currency['forex']:
                print(i)

            g = input('answer: ')
            g = g.upper()
            if g in currency['forex']:
                print('How much worth in USD?: ')
                h = int(input('quantity: '))
                if g == 'USD':
                    print(f'Your total is N{h * prices["usd sell price"]}')
                elif g == 'GBP':
                    print(f'Your total is N{h * prices["gbp sell price"]}')
                elif g == 'AUD':
                    print(f'Your total is N{h * prices["aud sell price"]}')
                elif g == 'EUR':
                    print(f'Your total is N{h * prices["eur sell price"]}')
                elif g == 'CAD':
                    print(f'Your total is N{h * prices["cad sell price"]}')
    
greetings()
menu()
    
matrix = [['c', 'a', 'm', 'p', 'u', 'x'], 
          ['i', 's'], 
          ['b', 'e', 's', 't'], 
          ['c', 'h', 'a', 'n', 'n', 'e', 'l']]

result = ' '.join(''.join(word) for word in matrix)

print(result)

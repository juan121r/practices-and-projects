import numpy as np

def calculate(list_of_numbers):
    # Case for list with less numbers
    if len(list_of_numbers) != 9:
        raise ValueError("List must contain nine numbers.")
    # Creating the empty dictionary
    dictionary = {
  'mean': [],
  'variance': [],
  'standard deviation': [],
  'max': [],
  'min': [],
  'sum': []
}
    # Converting to numpy array
    list_of_numbers = np.array(list_of_numbers)
    # Reshaping into 3 by 3 matrix
    list_of_numbers = list_of_numbers.reshape((3,3))
    # Getting and appending mean values
    dictionary['mean'].append(list_of_numbers.mean(axis=0).tolist())
    dictionary['mean'].append(list_of_numbers.mean(axis=1).tolist())
    dictionary['mean'].append(list_of_numbers.mean().tolist())   
    # Getting and appending variance values
    dictionary['variance'].append(list_of_numbers.var(axis=0).tolist())
    dictionary['variance'].append(list_of_numbers.var(axis=1).tolist())
    dictionary['variance'].append(list_of_numbers.var().tolist())
    # Getting and appending standard deviation values
    dictionary['standard deviation'].append(list_of_numbers.std(axis=0).tolist())
    dictionary['standard deviation'].append(list_of_numbers.std(axis=1).tolist())
    dictionary['standard deviation'].append(list_of_numbers.std().tolist())
    # Getting and appending maximum values    
    dictionary['max'].append(list_of_numbers.max(axis=0).tolist())
    dictionary['max'].append(list_of_numbers.max(axis=1).tolist())
    dictionary['max'].append(list_of_numbers.max().tolist())
    # Getting and appending minimun values
    dictionary['min'].append(list_of_numbers.min(axis=0).tolist())
    dictionary['min'].append(list_of_numbers.min(axis=1).tolist())
    dictionary['min'].append(list_of_numbers.min().tolist())
    # Getting and appending sum of indexes values
    dictionary['sum'].append(list_of_numbers.sum(axis=0).tolist())
    dictionary['sum'].append(list_of_numbers.sum(axis=1).tolist())
    dictionary['sum'].append(list_of_numbers.sum().tolist())
                            
    return dictionary

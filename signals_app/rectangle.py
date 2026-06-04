class Rectangle:

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __iter__(self):
        yield self.length
        yield self.width
    
    def __next__(self):
        dimensions = [self.length, self.width]

        if self.index >= len(dimensions):
            raise StopIteration
        
        value = dimensions[self.index]
        self.index += 1

        return value
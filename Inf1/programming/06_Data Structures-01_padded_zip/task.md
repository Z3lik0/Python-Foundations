Implement a function `padded_zip` which takes a list of lists `lists` as a positional argument, plus a keyword argument `padding`, which should be `None` by default.

The function should return a tuple of tuples where the i-th tuple contains the i-th element from each of the lists contained in `lists`. If some of the lists in the input are shorter, `padding` should be used in place of further elements. Note that `padded_zip` should work no matter how many lists are contained in `lists`.

The functionality is similar to Python's built-in `zip` function, however `padded_zip` should return a tuple of the same length as the longest input list, and it only strictly needs to work on lists of lists.

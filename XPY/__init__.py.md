# [<](../README.md)/[XPY](_.md)/[\_\_init__.py](__init__.py)

## /


## ?

### \_\_version__ = X
In Python, the `__version__` variable defines the version of a file. Within the XPY system, this variable is imported recursively across each level:
>```python
># XPY/__init__.py
>XPY.__version__ = "X"
>```
>>```python
>># XPY/*/__init__.py
>>from XPY import __version__ as XPY__version__
>>__version__ = XPY__version__ # "X"
>>```
>>>```python
>>># XPY/*/*/__init__.py
>>>from B import __version__ as B__version__
>>>__version__ = B__version__ # "X"
>>>```

Modifying the top-level `XPY.__version__` variable will update all sub-variables (`*.__version__`), provided that those sub-variables do not declare an explicit version of their own—such as in cases where objects are imported into branches where they would not otherwise exist.
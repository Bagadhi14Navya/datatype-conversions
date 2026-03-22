Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#DATATYPE CONVERSIONS
#INT
int(8)
8
int(4.5)
4
int("hello")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
int(1+2j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(1+2j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(9)
9.0
float(9.9)
9.9
float("hello")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("hello")
ValueError: could not convert string to float: 'hello'
float(1+2j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(1+2j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#string
#in string all conversions are possible because python depends on "string"
str(1)
'1'
str(1.1)
'1.1'
str('hey')
'hey'
str(1+2j)
'(1+2j)'
str(True)
'True'
str(False)
'False'
#complex
complex(1)
(1+0j)
complex(1.2)
(1.2+0j)
>>> complex('hello')
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    complex('hello')
ValueError: complex() arg is a malformed string
>>> complex(1+2j)
(1+2j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #boolean
>>> bool(1)
True
>>> bool(0)
False
>>> bool(2)
True
>>> (3)
3
>>> bool(3)
True
>>> bool(100)
True
>>> bool(-2)
True
>>> bool(-1)
True
>>> bool('hello')
True
>>> bool(2+1j)
True
>>> bool(8.9)
True
>>> bool(True)
True
>>> bool(False)
False

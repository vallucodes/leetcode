from typing import Callable
import threading

class FizzBuzz:
	def __init__(self, n: int):
		self.n = n

		threads = []

		for i in range(1, n + 1):
			if (i % 5 == 0 and i % 3 == 0):
				t = threading.Thread(target=self.fizzbuzz, args=(self.printFizzBuzz, ))
			elif (i % 5 == 0):
				t = threading.Thread(target=self.buzz, args=(self.printBuzz, ))
			elif (i % 3 == 0):
				t = threading.Thread(target=self.fizz, args=(self.printFizz, ))
			else:
				t = threading.Thread(target=self.number, args=(self.printNumber, i))

			t.start()
			threads.append(t)

		for t in threads:
			t.join()

	# printFizz() outputs "fizz"
	def fizz(self, printFizz: 'Callable[[], None]') -> None:
		printFizz()

	# printBuzz() outputs "buzz"
	def buzz(self, printBuzz: 'Callable[[], None]') -> None:
		printBuzz()

	# printFizzBuzz() outputs "fizzbuzz"
	def fizzbuzz(self, printFizzBuzz: 'Callable[[], None]') -> None:
		printFizzBuzz()

	# printNumber(x) outputs "x", where x is an integer.
	def number(self, printNumber: 'Callable[[int], None]', x: int) -> None:
		printNumber(x)

	def printFizz(self):
		print("fizz")

	def printBuzz(self):
		print("buzz")

	def printFizzBuzz(self):
		print("fizzbuzz")

	def printNumber(self, x):
		print(x)


s = FizzBuzz(15)


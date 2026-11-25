from decimal import Decimal, ROUND_HALF_EVEN, ROUND_HALF_UP
# MESL|MESL App Screenshots|3 : 5.45 to two significant digits
x = Decimal('5.45')
even = x.quantize(Decimal('0.1'), rounding=ROUND_HALF_EVEN)
up = x.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
opts = {'A': Decimal('5.4'), 'B': Decimal('5.5'), 'C': Decimal('5.35'), 'D': Decimal('5.54')}
print('MESL App Screenshots|3: half-even', even, '-> option', [k for k, v in opts.items() if v == even],
      '; half-up', up, '-> option', [k for k, v in opts.items() if v == up])

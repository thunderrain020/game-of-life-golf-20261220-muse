import glob
for row in glob.glob('/input/*'): number, number, number, *rows = open(row).read().split()
for start in range(0, int(number)): rows = [''.join(f"{value}#....."[4-sum((number, *row)[key:][:3].count('#') for row in (number, *rows)[y:][:3])] for key, value in enumerate(value)) for y, value in enumerate(rows)]
open('out'.join(row.split('in')), 'x').write('\n'.join(rows))
from colorama import Fore, init

init(autoreset=True)


def heart_shape(msg="Feliz Natal"):
  texto = msg + " "  
  lines = []
  i = 0

  for y in range(15, -15, -1):
    line = ""
    for x in range(-30, 30):
      f = ((x * 0.05) ** 2 + (y * 0.1) ** 2 - 1) ** 3 - (x * 0.05) ** 2 * (
          y * 0.1
      ) ** 3
      if f <= 0:
        line += texto[i % len(texto)]
        i += 1
      else:
        line += " "
    lines.append(line)

  print(Fore.RED + "\n".join(lines))
  print(Fore.GREEN + msg)


heart_shape()

input()
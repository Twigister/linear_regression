import json
import sys

def estimate_price(t0, t1, mileage):
  return t0 + t1 * mileage

if __name__ == "__main__":
  t0, t1, mileage = 0, 0, 0
  if len(sys.argv) != 2:
    print("Please enter the mileage of a car")
    exit(1)
  try:
    mileage = int(sys.argv[1])
    if mileage < 0:
      raise ValueError()
    with open("results.json", "r") as f:
      r = json.load(f)
    print(r)
    t0 = r['t0']
    t1 = r['t1']
  except ValueError:
    print("Please enter a single number as a single argument")
    exit(1)
  except Exception as e:
    print(e)
    print("Resorting to default values (0, 0)")
  finally:
    print(estimate_price(t0, t1, mileage))

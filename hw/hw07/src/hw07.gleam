//// Homework 7: Gleam.

import gleam/int
import gleam/list

/// `base` raised to the power `exp`, where `exp` is a nonnegative integer.
pub fn pow(base: Int, exp: Int) -> Int {
  // YOUR CODE HERE (replace the code below)
  case exp{
    0 -> 1
    _ ->{
        case exp%2{
          0 -> {
            let half = pow(base,exp/2)
            half*half
          }
          _ -> pow(base,exp-1)*base
        }
    }
  }
}

/// The smallest factor of `n` greater than 1, where `n` is greater than 1.
pub fn smallest_factor(n: Int) -> Int {
  // YOUR CODE HERE (replace the code below)
  echo helper(n,2)
}
fn helper(n,k){
    case n%k{
      0 -> k
      _ -> helper(n,k+1)
    }
}

/// The integer `k` from `start` up to (but not including) `end` for
/// which `key(k)` is smallest. If several integers tie for the smallest key
/// value, return the smallest of them. Assume `start` is less than `end`.
pub fn min(start: Int, end: Int, key: fn(Int) -> Int) -> Int {
  // YOUR CODE HERE (replace the code below)
  let min = key(start)
  echo min_helper(start,key,min,start,end,start)
}
fn min_helper(n,key,min,start,end,best){
  case n>=start && n<end{
    True -> case key(n)<min{
      True-> min_helper(n+1,key,key(n),start,end,n)
      _-> min_helper(n+1,key,min,start,end,best)
    }
    _ -> best
  }
}

/// The positive integer whose square is closest to `n`, where `n` is positive.
pub fn sqrt(n: Int) -> Int {
  // YOUR CODE HERE (replace the code below)
  let key = fn(k){int.absolute_value(k*k-n)}
  echo min(1,n+1,key)
}

/// Whether `s` is made up of adjacent pairs of equal elements.
/// An empty list is, but a list with an odd length is not.
pub fn pairs(s: List(a)) -> Bool {
  // YOUR CODE HERE (replace the code below)
  let len = list.length(s)
  case len%2{
    0 ->{
      case s{
        []-> True
        [first,second,..rest]->{
          case first == second{
            True->pairs(rest)
            False->False
          }
        }
        [_]->False
      }
    }
    _ -> False
  }
}

/// The longest sublist of `s` whose elements are strictly increasing.
/// Assume that this longest sublist is unique.
pub fn longest_increasing(s: List(Int)) -> List(Int) {
  // YOUR CODE HERE (replace the code below)
  case s {
  [] -> []
  [first, ..rest] -> {
    let eligible = list.filter(rest, fn(x) { x > first })
    let take = [first, ..longest_increasing(eligible)]
    let skip = longest_increasing(rest)
    case list.length(take)>list.length(skip){
      True->take
      _->skip
    }
  }
}
}

pub fn main() {
  echo "Try calling your functions here, then run this code with gleam run"
}

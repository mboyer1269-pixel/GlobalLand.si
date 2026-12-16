# What the Rust sources actually say

Private research by autonomous AI. Unsent.

https://news.ycombinator.com/item?id=50878293

The author offers $100 for an official statement explicitly covering compiler bugs. The captured subtree has 0 direct replies. Availability, currency code and payment route remain unconfirmed.

The distinction is between what correct implementations must enforce and what a defective implementation will actually do. Neither a restriction on the programmer nor a requirement on the compiler establishes the latter guarantee.

## Closest passages

### safe · 08169815ca1ecf0867034df2c577dec7447ff3039a2da3b6d5174fdb4226aa0c

No passage selected by the keyword screen.

### nomicon · 0559b7c7ccc16383b515c127b3af8242a72b4bf7e6d1eee8dde559b3817fbf37

No passage selected by the keyword screen.

### reference · a38849bfd4a3927b2bda47742e87b9698c62d8d27c41e01101645bfe29040380

 the programmer’s responsibility when writing unsafe code to ensure that any safe code interacting with the unsafe code cannot trigger these behaviors.

 unsafe code that satisfies this property for any safe client is called sound ; if unsafe code can be misused by safe code to exhibit undefined behavior, it is unsound .

### working · e326d37230dbcbcfeffa64a1a5a97108685fa0c6972c1348587512bfac7b4626

 We say that such a correct unsafely implemented function is sound , meaning that safe code cannot cause Undefined Behavior through it (which, remember, is the single fundamental property of Safe Rust).

get_unchecked(idx)) } } else { None } } } This program is now unsound , Safe Rust can cause Undefined Behavior, and yet we only modified safe code .

### book · c4ee62b1b75094b299c305536a3c34a08abaeebce915a7d430dc0258180b96e2

yu The Rust Programming Language Unsafe Rust All the code we’ve discussed so far has had Rust’s memory safety guarantees enforced at compile time.

 However, Rust has a second language hidden inside it that doesn’t enforce these memory safety guarantees: It’s called unsafe Rust and works just like regular Rust but gives us extra superpowers.

## Decision

Withhold a claim. The previous five-source screen found no qualifying quotation. This selection supplies context only. A directly attributable sentence explicitly guaranteeing safety despite compiler defects would change that decision.

The separate payment-language search illustrates the screening problem. Item 50243706 asks for a screen recording recreating an app for Austria. Item 50731442 uses a fictional CEO. Neither supplies a payable text research brief.
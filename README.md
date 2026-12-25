# Automated Reasoning: Introduction and Applications

Independent study companion to Larry Wos, Ross Overbeek, Ewing Lusk and Jim Boyle, McGraw-Hill, **second edition (1992)**, ISBN 0-07-911251-X.

Edition and structure: the guide uses the [authors' Argonne synopsis](https://www.mcs.anl.gov/research/projects/AR/book1.html) to align chapters 1–17 and printed start pages. The requested 1984 first edition has different pagination and remains unverified. Chapter labels below paraphrase the second-edition chapter titles. Every “Study section” is original and does not purport to match the book's printed section headings. The examples are new rather than copies of book exercises.

- [Chapter index](CHAPTERS.md)
- [Runnable Python and Rust lab](examples.md)
- [Bibliographic sources and limitations](REFERENCES.md)

To open the searchable reader locally, run `python3 -m http.server 8000` from the repository and visit `http://localhost:8000/`.

![Proof replay separates search from checking](assets/resolution.svg)

Our continuing theme is the distinction between a formal claim, a proof search, and independently checked evidence. The executable example is a finite, non-cryptographic Boolean status-wire exercise. It is not the general first-order/equality system OTTER presented in the book.

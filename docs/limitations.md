# Known limitations

Version 0.1.0 is a small first milestone, not a complete reproduction of the research paper.

1. The core algorithm enumerates chains and can become slow for larger posets.
2. The uniform-matroid constructor is limited to manageable ground-set sizes in the UI.
3. The application does not certify that an arbitrary supplied poset satisfies all hypotheses of every theorem in the paper.
4. The deletion formula of Theorem 6.6 is not implemented.
5. Gamma positivity is not implemented.
6. The poset diagram in Remark 7.4 is not reconstructed; only its polynomial is analyzed.
7. Numerical root computations cannot prove real-rootedness.
8. No result in this project establishes Conjecture 7.3.

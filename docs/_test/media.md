<picture>
  <source media="(max-width: 600px)" srcset="narrow.svg" />
  <img src="wide.svg" alt="media test" width="100%" />
</picture>

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="narrow.svg" />
  <source media="(prefers-color-scheme: dark)" srcset="wide.svg" />
  <img src="wide.svg" alt="media test 2" width="100%" />
</picture>

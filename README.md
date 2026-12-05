# Zectek Corporate Web Site

**The Solution for eTomorrow.**

This repository contains the source for the Zectek corporate web site, maintained by the Zectek Technology Group.

Zectek is a revolutionary collection of e-commerce marketplaces that connects manufacturers, distributors, retailers and consumers in a way that streamlines their commerce and communication, helping them do e-transactions in a smarter way that improves their success.

| | |
|---|---|
| **Site version** | 1.2 |
| **Last updated** | April 10, 2000 |
| **Site owner** | Marketing (J. McLane) |
| **Technical owner** | Technology Group (S. Walter) |
| **Webmaster** | webmaster@zectek.org |

## Site Map

| Page | File | Owner |
|---|---|---|
| Home | `index.html` | Marketing |
| Company Overview | `company.html` | Office of the CEO |
| e-Solutions | `solutions.html` | Technology Group |
| Management Team | `management.html` | Office of the CEO |
| Investor Relations | `investors.html` | Finance (R. O'Reilly) |
| Press Room | `news.html` | Marketing |
| Careers | `careers.html` | Office Manager |
| e-Store | `store.html` | Marketing |
| Contact Us | `contact.html` | Office Manager |

## Directory Structure

```
src/template.html    Shared header, navigation, sidebar and footer
src/pages/           Body content for each page
public/              The finished site: generated pages, stylesheet and images
build.py             Assembles the pages into public/
```

## Making Changes

1. Edit the page content in `src/pages/`. Changes to the header, navigation or footer go in `src/template.html`.
2. Rebuild the site:

   ```bash
   python3 build.py
   ```

3. Review your changes locally before publishing:

   ```bash
   python3 -m http.server 8000 --directory public
   ```

4. Commit both the source and the generated pages. Changes to the main branch are published to the live site automatically.

Do not edit the pages in `public/` directly. They are overwritten on every build.

## Content Guidelines

- All press releases must be approved by Marketing before posting.
- Financial figures on the Investor Relations page must be confirmed with the CFO. Figures are subject to change.
- Changes to executive titles should be reflected on the Management Team page, the Press Room and the news ticker.
- When updating any page, update the "Site last updated" date in `src/template.html`.
- The prototype demo area remains under construction until further notice from the Technology Group.

## Browser Support

The site is designed for an 800x600 display and has been tested with:

- Netscape Navigator 4.0 and above
- Microsoft Internet Explorer 5.0

Pages should remain usable over a 56K modem connection. Please keep images small.

## Known Issues

- The e-Cart is temporarily unavailable. Orders are taken by e-mail.
- The e-Newsletter sign-up and Contact Us forms are not yet connected to the back end.
- Arrows between Distributors, Zectek and Retailers are not shown in Fig. 1 of the e-Solutions page.

## Copyright

Copyright &copy; 1999-2000 Zectek. All rights reserved. Zectek, the Zectek logo, ZecMetrics and "The Solution for eTomorrow" are trademarks of Zectek.


<!-- New week: paste a `## <day> <Month> <year>` block at the top, under the intro,
     then run `uv run --with markdown python updates/build_updates.py`.
     Paste the email verbatim, minus the greeting, sign-off and meeting links. This page
     is public: also leave out passwords, personal email addresses and links to private
     Google docs. -->

# WIEMIP Weekly Updates

A record of emails sent to the WIEMIP community. 

## 14 December 2026

The IPCC Working Group I writing teams are in final stretch of developing the second order drafts and responding to comments from the first order drafts. If there are analyses and paper drafts you have in preparation that you think are responsive to IPCC and are not in touch with author teams please let me know so we can try to help communicate your work.

After conversations at AGU, we are researching methods to perform AI validation without uploading original work to maintain confidentiality (due to concerns about AI systems being trained on novel work). We will aim to provide a platform or recommendation for confidential application of AI validation in the coming weeks.

### Updates and calls for information

- Data as read through the wiemip_registry Python package is finalized. We’re still having cluster issues so please stay tuned for a materialized version of the final data.
- Authors: We would like to collect WIEMIP analysis code under the WIEMIP Github organization. This will provide a centralized public record of data and code versions for all analysis. I’ll be reaching out in the coming weeks to set up a Github repository for your code.
- Please send me details on any completed or upcoming presentations. This helps for tracking WIEMIP, and we’ll make them visible on [this page](/publications/).

### Upcoming meetings

- Olivia and Alex are leading a WIEMIP vegetation phenology meeting Dec 15 at 3PM UTC (4–5 pm CET; link in the email). They’ll present results so far on the saturation, recovery and irreversibility of vegetation phenology under climate overshoot.
- WIEMIP team permafrost on Dec 16th at 3PM UTC (link in the email).
- WIEMIP data discussion on Dec 16th at 4PM UTC (link in the email).
- Yi Xi is leading a permafrost meeting, Dec 18th at 2PM UTC (link in the email).

## 7 December 2026

Our HPC has been experiencing outages so validation is proceeding slower than planned, but at this point we do not envision any major changes to WIEMIP data read through the registry, with the exception of BiomeE overshoot data. We expect those data to be reprocessed by the start of next week. Thanks to all for your help in validating the WIEMIP archive.

Author note: expect your analysis code to be independently audited by AI once manuscripts come out (see [climateerrata.org](https://climateerrata.org)). This is becoming a common practice in science and it may be worth your time to run your code through an AI system to check for bugs before publication to avoid erratum or retraction.

### Upcoming meetings & info

- We’ll have a discussion on publishing WIEMIP data 16/12/2026 at 4PM UTC (link in the email). We’ll use this time to share our plans for archiving WIEMIP including possible hosting services.
- Mousong Wu is leading a meeting on compound extremes on 10/12/2026 at 1PM UTC (link in the email).
- Olivia Hau and Alex Winkler are leading a paper titled “Saturation, Recovery and Irreversibility of Vegetation Phenology under Climate Overshoot in the WIEMIP land model ensemble”. Please fill out this [when2meet](https://www.when2meet.com/?40233390-7853A) if you’d like to join the discussion. See below for a short note from Olivia and Alex.

### Phenology under overshoot paper

We are writing a WIEMIP paper on the saturation, recovery and irreversibility of vegetation phenology under climate overshoot. You can find the synopsis below.

If you'd like to join the discussion and help shape the paper, please put your availability in this [when2meet](https://www.when2meet.com/?40233390-7853A) for the week of Monday 14 December, 16:00–18:00 CET.

At the meeting we'll present the current state of the draft.

**Working title:** Saturation, Recovery and Irreversibility of Vegetation Phenology under Climate Overshoot in the WIEMIP land model ensemble

**Aim:** We assess how land surface phenology in the WIEMIP models responds to warming, whether these shifts saturate, and whether they recover after a temperature peak. The paper is phenology-focused: start of season (SOS), end of season (EOS) and growing-season length (GSL), benchmarked against satellite observations, with consequences for carbon, water and energy fluxes. Vegetation composition shifts (shifting PFTs) are considered only as a driver of apparent phenology change.

- **RQ1:** What are the phenology–temperature sensitivities (SOS, EOS, GSL in days K<sup>-1</sup>) in observations and in WIEMIP models under 1% CO2 forcing?
- **RQ2:** Under overshoot, do phenology shifts saturate, and do they recover once temperature declines? How much of the apparent change stems from PFT composition shifts?
- **RQ3:** How do these phenology changes propagate into the seasonality of carbon, water and energy fluxes?

## 30 November 2026

The submission deadline is tomorrow, Dec 1. We anticipate finalizing the WIEMIP archive by the end of the week. Due to IPCC needs, we’re going to fast-track publication of the WIEMIP archive, aiming for February 2027. We’ll have a discussion on publication of the archive during the week of December 14th. Please fill out the poll in the email to indicate your availability if you’re interested in attending.

### Upcoming meetings & info

- Paper leads: As a reminder, model POCs are listed in a spreadsheet (link in the email). Please make sure to reach out to modelers if you’re using their data.
- Rosie Fisher is writing a paper titled “The sensitivity of the Amazon the changing rainfall” - please reach out to her/add your name to the article plans if you’re interested in participating.
- The WIE EGU session is here (link in the email); feel free to submit abstracts!
- ICDC 12 is accepting abstracts until Dec 15th. More info in the email.

## 23 November 2026

A reminder on data availability: WIEMIP data are available to anyone as long as they follow the guidelines for crediting/authoring the WIEMIP modelers. Let people know to reach out to me ([tom@sparkclimate.org](mailto:tom@sparkclimate.org)) for access and I’ll provide access keys and/or access to the shared analysis environment. Models are still uploading so we’re holding off on making the data totally public (aiming for spring 2027) until we’re sure there are no more revisions.

### Upcoming meetings & info

- WIEMIP Lead Author meeting is tomorrow, Nov 24, at 4PM UTC.
- The WIE EGU session is here (link in the email); feel free to submit abstracts!
- ICDC 12 is accepting abstracts until Dec 15th. More info in the email.

### Protocol/data updates:

- The deadline for uploads is in a ~week (Dec 1). After this, upload keys will be disabled and we’ll finalize the WIEMIP archive.
- VL-1p5-CTAP is now on the hub! Simulations with these drivers would be appreciated by many of the overshoot papers.
- NEIVA-based fire emissions are now on the bucket. Access them on the hub by asking for `f<CH4/N2O/CO2>fire_neiva`. They’re computed from each model’s fFire/fFirePFT.

## 16 November 2026

### Upcoming meetings & info

- WIEMIP TCRE is meeting on Nov 9 at 1PM UTC
- The WIE EGU session is here (link in the email); feel free to submit abstracts!
- AGU is coming up. Please reach out to me if you have WIEMIP-related posters or presentations so I can start tracking them.
- Cross-post from ILMF: Postdoctoral researcher needed to work on integrating and evaluating different representations of leaf-scale C4 photosynthesis models in CLM-FATES. More information on the posting in the email.

### Protocol/data updates:

- VL-1p5-CTAP is now on the hub! Simulations with these drivers would be appreciated by many of the overshoot papers.
- Modelers: If possible, please upload fAllocWood to the bucket.

## 2 November 2026

### Upcoming meetings & info

- The WIE EGU session is here (link in the email); feel free to submit abstracts!
- AGU is coming up. Please reach out to me if you have WIEMIP-related posters or presentations so I can start tracking them.

### Protocol/data updates:

- Deadline: Please finish all runs by December 1st. This will give the WIEMIP team enough time to validate and reformat the data.
- The emissions data used to drive FaIR are on the Hub, along with some more benchmarking data

## 26 October 2026

### Upcoming meetings & info

- Deadline: The next WIEMIP lead author meeting is scheduled for 3PM UTC on October 29th. Lead authors (if you are a new lead author, or know of one, let me know): please come with a zero-order draft (one page, title, structure of the paper, any figure ideas) to this meeting and be prepared to present in ~3 minutes (with or without a slide)
- Xinrui Liu is leading a WIEMIP SCM meeting 27/10 at 2PM UTC
- Becky Varney is leading a WIEMIP Global Soils meeting 28/10 at 2:30PM UTC
- Laura Eifler is leading a fire update meeting on 29/10 at 2PM UTC
- Garry Hayman is leading a WIEMIP BVOC meeting 30/10 at 4PM UTC
- AGU is coming up. Please reach out to me if you have WIEMIP-related posters or presentations so I can start tracking them.

### Protocol/data updates:

- Deadline: Please finish all runs by December 1st. This will give the WIEMIP team enough time to validate and reformat the data.
- The WIEMIP team is beginning to move out on data finalization, so each file will be tagged “finalized” or similar in the registry in the coming week(s).
- We’ve added some questions to answer before adding your name to a paper in the authorship guidelines. Feel free to comment on them.

## 20 October 2026

### Upcoming meetings & info

- The WIE special issue is live! It will receive a dedicated SI page once the first preprint is submitted.
- Christina Schädel is leading a permafrost + overshoot meeting on Oct 21 at 2PM UTC

### Protocol/data updates:

- Variable request: If possible, please upload layered soilT along with your model's soil depths.
- 1p5 scenario: We're revising the VL-1p5-CTAP scenario. We’re regenerating the drivers and will have them out by next week. Please hold on running this scenario until the data are finalized.
- WIEMIP registry updates:
    - The package on the hub now supports calculating active layer thickness from model soil temperatures - thanks Remi! Docs [here](/docs/api/wiemip_registry/core.html#calculate_alt). If you have a function that you’d like to add to the package, reach out and we’ll integrate it.
    - I changed days per year from 365.25 to 365. This will have a minor impact on annual sums of flux calculations.
    - The package now includes a standardized colormap for WIEMIP scenario data. Please use it for your analyses. Docs [here](/docs/api/wiemip_registry/const.html#SCENARIO_COLORS).
    - We’ve changed some scenario names from \_cf to \_ctap (constant temperature after peak). This will be changed in the registry in the upcoming days, so be prepared to migrate your scripts.

## 12 October 2026

### Upcoming meetings & info

- Deadline: The next WIEMIP lead author meeting is scheduled for 3PM UTC on October 29th. Lead authors: please come with a zero-order draft (one page with title, structure of the paper, and any figure ideas) to this meeting and be prepared to present in ~3 minutes (with or without a slide)
- Rebecca Varney is leading a Permafrost meeting October 13 at 1PM UTC
- **AGU is coming up**. Please reach out to me if you have WIEMIP-related posters or presentations so I can start tracking them.

### Protocol/data updates:

- Two new future scenarios (VL-CF-PolMIP and VL-1p5-CTAP) are being uploaded to the bucket. Once they're available, please run them if you’re able, and prioritize VL-CF-PolMIP over VL-1p5-CTAP. You should be able to start from historical spinups. These experiments will be very useful as a baseline for overshoot simulations.
- Deadline: Please upload (and QA) all runs by December 1st. This will give the WIEMIP team enough time to validate and reformat the data so analyses can proceed smoothly.
- Modelers: Please upload PFT-level outputs where possible (including the landCoverFrac variable). These data are extremely useful for emulators.

## 5 October 2026

### Upcoming meetings & info

- Juliette Bernard is leading a WIEMIP Non-CO2 GHG meeting tomorrow, Oct 6th, at 1PM UTC
- AGU is coming up. Please reach out to me if you have WIEMIP-related posters or presentations so I can start tracking them.

### Protocol/data updates:

- The progress tracker is now updated automatically with data that’s on the bucket (<https://wiemip.github.io/progress-tracker/>)
- We have the stabilization data generated and will push it to modelers this week or next
- Modelers: If possible, please upload layered soil carbon and rh. These will be very helpful with the Global Soils paper.
    - If you regridded the input data, please upload it as this will save time in postprocessing.

## 28 September 2026

### Upcoming meetings & info

- A WIEMIP global soils meeting will be held on Wed, Sept 30th, at 2PM UTC
- The special collection for WIEMIP will be live in the next few days

### Protocol/data updates:

- We’re going to create a standardized palette for WIEMIP that will be accessible on the Hub - if you have experience with this, or want to provide input, please reach out
- If you would like access to the Hub or WIEMIP data, please reach out - and feel free to share my email with anyone interested
- Modelers: Please provide information on your model’s treatment of fire and PFT composition in the Overleaf document (see email “WIEMIP fire emissions and PFT information”)

## 21 September 2026

### Upcoming meetings & info

- We’ve submitted an EGU session proposal (CL3.1: Warming-Induced Emissions and Earth System Feedbacks: Overshoot, (Ir)Reversibility, and the Carbon Budget) - stay tuned for updates!
- Thomas Gasser is leading a meeting on the ELUC translation paper on Tuesday, Sept 22, at 2PM UTC
- Zhen Zhang is leading a meeting on wetland methane and overshoot on Tuesday, Sept 22, at 3PM UTC
- Thomas Gasser is leading a meeting on warming and SCMs on Friday, Sept 25, at 2PM UTC

### Protocol/data updates:

- The validation page is up-to-date with 1pctCO2 and overshoot submissions (see "WIEMIP validation site" at wiemip.github.io)
- ILAMB data is on the JupyterHub. If you’d like to see any other datasets uploaded, let me know.

## 9 September 2026

### Upcoming meetings & info

- Becky Varney is leading a TCRE follow up meeting on Friday, Sept 11, at 2PM UTC.
- Laura Eifler is leading a fire follow-up meeting on Monday, Sept 14, at 3PM UTC.

### Paper updates:

- I’ve collected a list of model/data leads here (link in the email). I’ve included one team member per modeler for now - please reach out if you’d like to be included in the list.

### Protocol/data updates:

- The recording for the JupyterHub training is in the shared drive (link in the email). Feel free to email me with any questions.
- Monthly aggregates of WIEMIP drivers for analysis are now available on the hub, under wiemip/1pctCO2|overshoot/input/
- We’re still working on the 1.5° scenario - stay tuned

## 3 September 2026

### Upcoming meetings & info

- There is an overshoot conference in Beijing on the 24-25th of November. The abstract deadline is September 6th. See the [website](https://overshootconference.org) for more details. If you’re interested in attending (or already attending) and presenting information on WIEMIP, please reach out to me, Ben Poulter, and Chris Jones.

### Paper updates:

- From Becky Varney: In the 'Global soils' paper we are investigating the sensitivity of biogeochemical fluxes in 1% scenarios and to do this we need RAD simulations, not just COU and BGC. We kindly ask modelling centres to run these additional RAD simulations so we can have the data we need to research this.

### Protocol/data updates:

- We’ve created a [validation site](https://d31938ghkxwp9r.cloudfront.net/) (login in the email) where you can browse WIEMIP data by model and variable. This site relies on the Python package developed to analyze WIEMIP data. I’ve already confirmed weighting methods with most modeling groups. The site will update every night to incorporate new submissions and will populate with more variables as they finish processing.
- Modelers: To support the global soils paper vertically resolved soilC and Rh are important, so if you’re able to supply these please do!

## 31 August 2026

### Upcoming meetings & info:

- Becky Varney is leading a WIEMIP soil carbon meeting on Wednesday, Sept 2, at 2PM UTC.
- Juliette Bernard is leading a meeting on accounting for non-CO2 WIE on Friday, Sept 4, at 1PM UTC.
- The JupyterHub training will take place on Tuesday, Sept 8, at 2PM UTC. We’ll cover how to set it up and how to run simple analyses.

### Paper updates:

- WIEMIP planned analyses and papers are getting traction in the IPCC First Order drafts of Chapters 4, 5, and 9. Please keep up the hard work to get the papers in before the deadline!
- Modelers: Please fill out this table (link in the email) with your model’s details. We’ve added a couple of rows on peatland representation, so if you’ve already filled it out give it a second look.

### Protocol/data updates:

- Model simulation deadline is today (08/31). Thanks all!
- We’re redefining some variables related to methane to make analysis simpler - keep an eye on the data request GitHub page for updates.
- Keep an eye on wiemip.github.io. We’ll put up a site soon where modelers can validate global and regional sums of their data on the fly.

## 24 August 2026

The August 31st simulation deadline is fast approaching, so please submit data!

### Upcoming meetings & info:

- Shania will be reaching out to paper leads to coordinate tracking in a new spreadsheet. Going forward, please CC me, Shania and Ben on paper planning emails.
- Please fill out this [when2meet](https://www.when2meet.com/?38092116-bX42o) if you’re interested in a training session for the WIEMIP JupyterHub.

### Paper updates:

- We’re planning to include an announcement on the WIEMIP list of planned papers in an upcoming CMIP Digest. AerChemMIP and RFMIP included a list of their planned articles, analyses, and authors in the last Digest. We thought this would be a good opportunity to advertise WIEMIP. Please reach out to me if you’d like your paper idea excluded from the Digest.
- Zhen Zhang will be leading a paper on the responses of wetland methane to overshoot. Please reach out to him if you’re interested in joining a planning meeting the week of September 7th.

### Protocol/data updates:

- I’ve put together some documentation on the JupyterHub [here](/docs/api/wiemip_registry.html). Please raise an issue in the [associated GitHub repository](https://github.com/WIEMIP/wiemip-data-registry/issues) if you run into any issues.
- CLM-FATES, ORCHIDEE, and LPJ-GUESS’s overshoot results will be ready mid-Sept.
- We’re still working on the 1.5° stabilization scenario - stay tuned.

## 17 August 2026

The August 31 simulation deadline is fast approaching, so please submit data if possible!

### Upcoming meetings:

- Joe Clarke is leading a meeting on progress for the Overshoot group tomorrow (2026/08/18) at 9AM MDT/3UTC. Please reach out to him if you'd like to join.

### Protocol/data updates:

- Some models have revised their methane output and re-uploaded to the Wasabi bucket. Anyone doing analyses with methane fluxes should re-download or use overwrite=True with functions on the JupyterHub.
- **Modelers:** Juliette Bernard and I have reached out regarding validation of methane/n2o and land carbon stock, respectively. Please respond to these emails at your earliest convenience. If you have suggestions on how to better manage data QA/QC, please email me.

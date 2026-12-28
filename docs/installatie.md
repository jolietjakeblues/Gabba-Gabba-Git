# Installatie en configuratie

Installeer [Git](https://git-scm.com/downloads) en eventueel [VS Code](https://code.visualstudio.com/). Open een terminal en controleer:

```bash
git --version
git config --global user.name "Jouw naam"
git config --global user.email "jouw-email@example.org"
git config --global init.defaultBranch main
```

Gebruik desgewenst het noreply-adres dat GitHub in je accountinstellingen toont. Naam en e-mail in commits zijn metadata en bewijzen op zichzelf geen identiteit.

## VS Code

Open een projectmap. Via Source Control zie je gewijzigde bestanden. Met het plusteken selecteer je wijzigingen; met Commit leg je ze vast. Via Terminal > New Terminal kun je dezelfde handelingen met commando's uitvoeren.

Voor push naar GitHub heb je authenticatie nodig, bijvoorbeeld via Git Credential Manager of SSH. Sla nooit tokens op in de repository.

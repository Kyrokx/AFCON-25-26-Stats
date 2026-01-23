def get_flag(country_name: str) -> str:
    match country_name:
        case "Morocco":
            return "🇲🇦"
        case "Comoros":
            return "🇰🇲"
        case "Mali":
            return "🇲🇱"
        case "Zambia":
            return "🇿🇲"
        case "South Africa":
            return "🇿🇦"
        case "Angola":
            return "🇦🇴"
        case "Egypt":
            return "🇪🇬"
        case "Zimbabwe":
            return "🇿🇼"
        case "Congo DR":
            return "🇨🇩"
        case "Benin":
            return "🇧🇯"
        case "Senegal":
            return "🇸🇳"
        case "Botswana":
            return "🇧🇼"
        case "Nigeria":
            return "🇳🇬"
        case "Tanzania":
            return "🇹🇿"
        case "Tunisia":
            return "🇹🇳"
        case "Uganda":
            return "🇺🇬"
        case "Burkina Faso":
            return "🇧🇫"
        case "Equatorial Guinea":
            return "🇬🇶"
        case "Algeria":
            return "🇩🇿"
        case "Sudan":
            return "🇸🇩"
        case "Ivory Coast":
            return "🇨🇮"
        case "Mozambique":
            return "🇲🇿"
        case "Cameroon":
            return "🇨🇲"
        case "Gabon":
            return "🇬🇦"
        case _:
            return "🏳️"

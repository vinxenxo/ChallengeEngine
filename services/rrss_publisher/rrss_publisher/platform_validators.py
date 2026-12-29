from dataclasses import dataclass

@dataclass(frozen=True)
class ValidationReport:
    platform: str
    rules_version: str
    blocking: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    @property
    def valid(self): return not self.blocking

def _base(platform, content, title_max, description_max, privacy):
    errors=[]; warnings=[]
    if not isinstance(content.get("title"),str) or not 1 <= len(content["title"]) <= title_max: errors.append("title_length")
    if not isinstance(content.get("description"),str) or len(content["description"]) > description_max: errors.append("description_length")
    if content.get("privacy") not in privacy: errors.append("privacy")
    if not isinstance(content.get("hashtags"),list) or len(content["hashtags"]) > 50: errors.append("hashtags")
    return ValidationReport(platform, "v1", tuple(errors), tuple(warnings))
def validate_youtube(c): return _base("youtube",c,100,5000,{"private","unlisted","public"})
def validate_instagram(c): return _base("instagram",c,2200,2200,{"public"})
def validate_facebook(c): return _base("facebook",c,255,63206,{"public","private"})
def validate_tiktok_manual(c): return _base("tiktok_manual",c,150,2200,{"public","private"})
VALIDATORS={"youtube":validate_youtube,"instagram":validate_instagram,"facebook":validate_facebook,"tiktok_manual":validate_tiktok_manual}

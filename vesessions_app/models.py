""" Define the record models"""
from django.db import models
from django.urls import reverse  # To generate URLS by reversing URL patterns
from django.db.models import UniqueConstraint
from django.db.models.functions import Lower

# Database Models


class Session(models.Model):
    """ Session Table Definition """
    dateTime = models.CharField('Date Time', max_length=40,
                                unique=True)
    slug = models.SlugField(max_length=50)
    teamId = models.CharField('Team ID',
                              max_length=50)
    teamName = models.CharField('Team Name',
                                max_length=50,
                                default=' ')
    contactEmail = models.CharField('Team Contact Email',
                                    max_length=50)
    teamLeadCall = models.CharField('Team Lead Call Sign',
                                    max_length=6,
                                    default=' ')
    teamLeadName = models.CharField('Team Lead Name',
                                    max_length=50,
                                    default=' ')
    totalNew = models.IntegerField('Total New',
                                   default=0)
    totalUpgrade = models.IntegerField('Total Upgrades',
                                       default=0)
    newTechCount = models.IntegerField('New Technician Class',
                                       default=0)
    newGeneralCount = models.IntegerField('New General Class',
                                          default=0)
    newExtraCount = models.IntegerField('New Extra Class',
                                        default=0)
    upgradeTechCount = models.IntegerField('Upgraded Technician Class',
                                           default=0)
    upgradeGeneralCount = models.IntegerField('Upgraded General Class',
                                              default=0)
    upgradeExtraCount = models.IntegerField('Upgraded Extra Class',
                                            default=0)
    techPassed = models.IntegerField('Passed Techician Exam',
                                     default=0)
    generalPassed = models.IntegerField('Passed General Exam',
                                        default=0)
    extraPassed = models.IntegerField('Passed Extra Exam',
                                      default=0)
    techFailed = models.IntegerField('Failed Techinican Exam',
                                     default=0)
    generalFailed = models.IntegerField('Failed General Exam',
                                        default=0)
    extraFailed = models.IntegerField('Failed Extra Exam',
                                      default=0)

    def __repr__(self):
        return f"Session('{self.dateTime}', '{self.teamId}', '{self.teamName}',  '{self.contactEmail}',  \
        '{self.teamLeadCall}', '{self.teamLeadName}', '{self.totalNew}', '{self.totalUpgrade}', '{self.newTechCount}', \
        '{self.newGeneralCount}', '{self.newExtraCount}', '{self.upgradeTechCount}', '{self.upgradeGeneralCount}', \
        '{self.upgradeExtraCount}', '{self.techPassed}', '{self.generalPassed}', '{self.extraPassed}', '{self.techFailed}', \
        '{self.generalFailed}', '{self.extraFailed}')"

    def display_applicants(self):
        """ Creates a string for the Applicants.  This is required to display applicants in Admin """
        return ', '.join(Applicant.callsign for Applicant in self.applicant.all())

    def get_absolute_url(self):
        return reverse("model_detail", kwargs={"pk": self.pk})

    class Meta:
        ordering = ['dateTime']


class Applicant(models.Model):
    """Applicant Table"""
    frn = models.CharField('FRN',
                           max_length=10,
                           unique=True,
                           primary_key=True)
    slug = models.SlugField(max_length=50)
    first_name = models.CharField('First Name',
                                  max_length=25,
                                  default=' ')
    middle_initial = models.CharField('Middle Initial',
                                      max_length=1,
                                      default=' ')
    last_name = models.CharField('Last Name',
                                 default=' ',
                                 max_length=25)
    suffix = models.CharField('Suffix',max_length=20,
                              blank=True,
                              null=True,
                              choices=(('', ''), ('JR', 'Junior'), ('SR', 'Senior'),
                                       ('I', 'I'), ('II', 'II'), ('III', 'III'), ('IV', 'IV'))
                              )
    email = models.EmailField('Email',
                              blank=True,
                              max_length=50,
                              unique=True)
    phone = models.CharField('Phone',
                             blank=True,
                             null=True,
                             max_length=15)
    address1 = models.CharField('Address 1',
                                blank=True,
                                max_length=50)
    address2 = models.CharField('Address 2',
                                blank=True,
                                null=True,
                                max_length=50)
    city = models.CharField('City',
                            blank=True,
                            max_length=25)
    state = models.CharField('State', max_length=50,
                             choices=(
                                 ('AL', 'Alabama'), ('AK', 'Alaska'), ('AZ',
                                                                       'Arizona'), ('AR', 'Arkansas'), ('CA', 'California'),
                                 ('CO', 'Colorado'), ('CT', 'Connecticut'), ('DE',
                                                                             'Deleware'), ('FL', 'Florida'), ('GA', 'Georia'),
                                 ('HI', 'Hawaii'), ('ID', 'Idaho'), ('IL',
                                                                     'Illinois'), ('IN', 'Indiana'), ('IA', 'Iowa'),
                                 ('KS', 'Kansas'), ('KY', 'Kentucky'), ('LA',
                                                                        'Louisiana'), ('ME', 'Maine'), ('MD', 'Maryland'),
                                 ('MA', 'Massacheuset'), ('MI', 'Michican'), ('MN',
                                                                              'Minnesota'), ('MS', 'Mississippi'), ('MO', "Missouri"),
                                 ('MT', 'Montana'), ('NE', 'New England'), ('NV',
                                                                            'Nevada'), ('NH', 'New Hampshire'), ('NJ', 'New Jersey'),
                                 ('NM', 'New Mexico'), ('NY', 'New York'), ('NC',
                                                                            'North Carolina'), ('ND', 'North Dakota'),
                                 ('OH', 'Ohio'), ('OK', 'Oklahoma'), ('OR',
                                                                      'Oregan'), ('PA', 'Pennsyvania'), ('RI', 'Rhode Island'),
                                 ('SC', 'South Carolina'), ('SD', 'South Dakota'), ('TN',
                                                                                    'Tennesee'), ('TX', 'Texas'), ('UT', 'Utah'),
                                 ('VT', 'Vermont'),  ('VA', 'Virginia'), ('WA',
                                                                          'Washington'), ('WV', "West Virgina"), ('WI', 'Wisconnsin'),
                                 ('WY', 'Wyoming'), ('DC', "Washington DC")
                             ))
    zip_code = models.CharField('Zip Code',
                                blank=True,
                                max_length=10)
    callsign = models.CharField('Call Sign',
                                null=True,
                                max_length=6,
                                blank=True,
                                unique=True)
    licenseClass = models.CharField('License Class',
                                    blank=True,
                                    null=True,
                                    max_length=10)
    session = models.ManyToManyField(
        Session, related_name='applicant')

    def __repr__(self):
        return f"applicant( '{self.frn}', '{self.first_name}', '{self.middle_initial}', '{self.last_name}', \
        '{self.suffix}', '{self.email}', '{self.phone}', '{self.address1}', '{self.address2}', '{self.city}', '{self.state}', \
        '{self.zip_code}', '{self.callsign}', '{self.licenseClass}', '{self.session}', )"

    def get_absolute_url(self):
        return reverse("model_detail", kwargs={"pk": self.pk})

    class Meta:
        ordering = ['last_name']
        constraints = [
            UniqueConstraint(
                Lower('frn'),
                name="applicant_frn__unique",
                violation_error_message="Applicant with FRN  already exists in  database!"
            ),

            UniqueConstraint(
                Lower('email'),
                name="applicant_email_unique",
                violation_error_message="Applicant with Email Address  already exists in database!"
            ),
        ]


class Exam(models.Model):
    """ Exam Table"""
    type = models.CharField('Type',
                            null=True,
                            max_length=10)
    testPool = models.CharField('Test Pool',
                                null=True,
                                max_length=10)
    testId = models.IntegerField('Test ID',
                                 default=0)
    element = models.IntegerField('Element',
                                  default=0)
    startedBy = models.CharField('Started By',
                                 null=True,
                                 max_length=6)
    startedAt = models.CharField('Started At',
                                 null=True,
                                 max_length=25)
    stoppedBy = models.CharField('Stopped By',
                                 null=True,
                                 max_length=6)
    stoppedAt = models.CharField('Stopped At',
                                 null=True,
                                 max_length=25)
    passed = models.BooleanField('Passed?',
                                 default=False)
    signed = models.BooleanField('Signed',
                                 default=False)
    closed = models.BooleanField('Closed',
                                 default=False)
    change_call = models.BooleanField('Change Call?',
                                      default=False)
    change_name = models.BooleanField('Change Name?',
                                      default=False)
    change_address = models.BooleanField('Change Address?',
                                         default=False)
    has_felony = models.BooleanField('Has Felony?',
                                     default=False)
    should_renew = models.BooleanField('Should Renew?',
                                       default=False)
    veSignCall1 = models.CharField('Signing VE 1 Call Sign',
                                   null=True,
                                   max_length=6)
    veSignName1 = models.CharField('Signing VE 1 Name',
                                   null=True,
                                   max_length=25)
    veSignCall2 = models.CharField('Signing VE 2 Call Sign',
                                   null=True,
                                   max_length=6)
    veSignName2 = models.CharField('Signing VE 2 Namen',
                                   null=True,
                                   max_length=25)
    veSignCall3 = models.CharField('Signing VE 3 Call Sign',
                                   null=True,
                                   max_length=6)
    veSignName3 = models.CharField('Signing VE 3 Name',
                                   null=True,
                                   max_length=25)
    uploadedVEC = models.BooleanField('Uploaded to VEC?',
                                      default=False)
    resultInULS = models.BooleanField('Results in ULS?',
                                      default=False)
    sessionDateTime = models.CharField('Session Date Time',
                                       null=True,
                                       max_length=25)
    applicant = models.ForeignKey(
        Applicant,  on_delete=models.CASCADE)

    class Meta:
        ordering = ['type']

    def __repr__(self):
        return f"exam('{self.type}', '{self.testPool}', '{self.testId}', '{self.element}', '{self.startedBy}', '{self.startedAt}', \
        '{self.stoppedBy}', '{self.stoppedAt}', '{self.passed}', '{self.signed}, '{self.closed}, '{self.change_call}', \
        '{self.change_name}', '{self.change_address}', '{self.has_felony}', \
        '{self.should_renew}, '{self.veSignCall1}', '{self.veSignName1}', '{self.veSignCall2}', '{self.veSignName2}', \
        '{self.veSignCall3}', '{self.veSignName3}','{self.uploadedVEC}', '{self.resultInULS}', '{self.sessionDateTime}', '{self.applicant}' )"

    def get_absolute_url(self):
        return reverse("model_detail", kwargs={"pk": self.pk})


class ves(models.Model):
    """VE Table"""
    veCall = models.CharField('Call Sign', max_length=6, unique=True)
    slug = models.SlugField(max_length=50)
    veLicenseClass = models.CharField(
        'License Class', null=True, max_length=15)
    veLicenseExpiration = models.CharField(
        'License Expiration', null=True, max_length=10)
    veFRN = models.CharField('FRN', null=True, max_length=10, unique=True)
    veFirstName = models.CharField('First Name', null=True, max_length=20)
    veLastName = models.CharField('Last Name', null=True, max_length=50)
    veSessionCount = models.IntegerField('Session Count', null=True,
                                         default='nil')
    veSignCount = models.IntegerField('Sign Count', null=True,
                                      default='nil')
    veMemberId = models.CharField('Member ID',
                                  blank=True,
                                  null=True,
                                  max_length=20)
    veNumber = models.CharField('Number', null=True,
                                blank=True,
                                max_length=75)
    veAddress = models.CharField('Address', blank=True,
                                 max_length=100)
    vePhone = models.CharField('Phone',
                               null=True,
                               max_length=20)
    batPhone = models.CharField('Bat Phone', null=True,
                                blank=True,
                                max_length=20)
    hhline = models.CharField('Hamshack Hotline', null=True,
                              blank=True,
                              max_length=20)
    hoip = models.CharField('Hams over IP', null=True,
                            blank=True,
                            max_length=20)
    veEmail = models.EmailField('Email',
                                max_length=50,
                                unique=True)
    veAffiliation = models.CharField('Affiliation',
                                     null=True,
                                     max_length=20)
    veDateJoined = models.CharField('Date Joined',
                                    null=True,
                                    max_length=10)
    clubMember = models.CharField('Club Member', blank=True,
                                  null=True,
                                  max_length=5)
    veNotes = models.TextField('Notes',
                               null=True, blank=True,
                               max_length=200)
    veAddedExamTools = models.CharField('Added to ExamTools',max_length=10, default=True)
    veActive = models.BooleanField('Active',
                                   default=False)
    veAnchorage = models.BooleanField('Anchorage',
                                      default=False)
    veARRL = models.BooleanField('ARRL',
                                 default=False)
    veCentralAlabama = models.BooleanField('Central Alabama',
                                           default=False)
    veGEARS = models.BooleanField('Gears',
                                  default=False)
    veGLAARG = models.BooleanField('GLAARG',
                                   default=False)
    veJefferson = models.BooleanField('Jefferson',
                                      default=False)
    veLaurel = models.BooleanField('Laurel',
                                   default=False)
    veMRAC = models.BooleanField('MRAC',
                                 default=False)
    veMoKAN = models.BooleanField('MoKan',
                                  default=False)
    veSandarc = models.BooleanField('Sandarc',
                                    default=False)
    veSunnyvale = models.BooleanField('Sunnyvale',
                                      default=False)
    veW4VEC = models.BooleanField('W4VEC',
                                  default=False)
    veW5YI = models.BooleanField('W5YI',
                                 default=False)
    veWCAR = models.BooleanField('WCAR',
                                 default=False)

    def __repr__(self):
        return f"ves('{self.veCall}', '{self.veLicenseClass}', '{self.veFirstName}', '{self.veLastName}', '{self.veSessionCount}', \
        '{self.veSignCount}', '{self.veLicenseClass}', '{self.veLicenseExpiration}', '{self.veFRN}', '{self.veMemberId}', '{self.veNumber}', \
        '{self.veAddress}', '{self.vePhone}', '{self.batPhone}', '{self.hhline}', '{self.hoip}', '{self.veEmail}', '{self.veAffiliation}', \
        '{self.veDateJoined}', '{self.clubMember}', '{self.veNotes}', '{self.veAddedExamTools}', '{self.veActive}', '{self.veAnchorage}', '{self.veARRL}', \
        '{self.veCentralAlabama}', '{self.veGEARS}', '{self.veGLAARG}', '{self.veJefferson}', '{self.veLaurel}', '{self.veMRAC}',\
        '{self.veMoKAN}', '{self.veSandarc}', '{self.veSunnyvale}', '{self.veW4VEC}', '{self.veW5YI}', '{self.veWCAR}' )"

    class Meta:
        constraints = [
            UniqueConstraint(
                Lower('veFRN'),
                name="ves_frn__unique",
                violation_error_message="VE with FRN  already exists in database!"
            ),

            UniqueConstraint(
                Lower('veCall'),
                name="ve_callsign_unique",
                violation_error_message="VE with Callsign  already exists in database!"
            ),
            UniqueConstraint(
                Lower('veEmail'),
                name="ve_Email_unique",
                violation_error_message="VE with Email  already exists in database!"
            ),
        ]

    class Meta:
        verbose_name_plural = "VEs"

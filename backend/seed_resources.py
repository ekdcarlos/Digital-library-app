from app import create_app, db
from app.models.resource import Resource

app = create_app()

# FULL SEED SCRIPT - MIXED (OPEN ACCESS & LIBRARY SUBSCRIPTION)
sample_resources = [
    # =====================================================================
    # SECTION 1: OPEN ACCESS RESOURCES (✅ Free for everyone)
    # =====================================================================
    {
        'title': 'Introduction to Computer Science',
        'authors': 'OpenStax',
        'journal': 'OpenStax Textbook',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://openstax.org/details/books/introduction-computer-science',
        'abstract': 'Covers foundational concepts like algorithms, data structures, computer systems, and software development through engaging, hands-on activities.'
    },
    {
        'title': 'Introduction to Python Programming',
        'authors': 'OpenStax',
        'journal': 'OpenStax Textbook',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://openstax.org/details/books/introduction-python-programming',
        'abstract': 'A beginner-friendly textbook featuring an embedded, interactive code runner that allows students to test their knowledge without leaving the page.'
    },
    {
        'title': 'Principles of Data Science',
        'authors': 'OpenStax',
        'journal': 'OpenStax Textbook',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://openstax.org/details/books/principles-data-science',
        'abstract': 'Blends real and fictional scenarios with in-depth coverage of data ethics, AI, and hands-on Python examples to make data science accessible.'
    },
    {
        'title': 'Foundations of Information Systems',
        'authors': 'OpenStax',
        'journal': 'OpenStax Textbook',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://openstax.org/details/books/foundations-information-systems',
        'abstract': 'Bridges the gap between IT systems theory and application, including new material on large language models (LLMs) and generative AI.'
    },
    {
        'title': 'Think Python: How to Think Like a Computer Scientist',
        'authors': 'Downey, A. B.',
        'journal': 'Open Textbook Library',
        'year': 2015,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://open.umn.edu/opentextbooks/textbooks/think-python-how-to-think-like-a-computer-scientist',
        'abstract': 'A concise introduction to software design using Python, intended for people with no programming experience.'
    },
    {
        'title': 'An Introduction to Computer Networks',
        'authors': 'Dordal, P. L.',
        'journal': 'Open Textbook Library',
        'year': 2014,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://open.umn.edu/opentextbooks/textbooks/an-introduction-to-computer-networks',
        'abstract': 'A free and open general-purpose computer-networking textbook covering LAN, internetworking, and transport layers.'
    },
    {
        'title': 'Attention Is All You Need',
        'authors': 'Vaswani, A., Shazeer, N., Parmar, N., et al.',
        'journal': 'arXiv',
        'year': 2017,
        'doi': '10.48550/arXiv.1706.03762',
        'is_open_access': True,
        'access_url': 'https://arxiv.org/abs/1706.03762',
        'abstract': 'The dominant sequence transduction models are based on complex recurrent or convolutional neural networks. We propose the Transformer, based solely on attention mechanisms.'
    },
    {
        'title': 'BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding',
        'authors': 'Devlin, J., Chang, M. W., Lee, K., & Toutanova, K.',
        'journal': 'arXiv',
        'year': 2019,
        'doi': '10.48550/arXiv.1810.04805',
        'is_open_access': True,
        'access_url': 'https://arxiv.org/abs/1810.04805',
        'abstract': 'We introduce a new language representation model called BERT, which stands for Bidirectional Encoder Representations from Transformers.'
    },
    {
        'title': 'Journal of Universal Computer Science',
        'authors': 'Various',
        'journal': 'DOAJ',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://doaj.org/toc/0948-695X',
        'abstract': 'An open-access journal published by Graz University of Technology covering all aspects of computer science.'
    },
    {
        'title': 'Open Computer Science',
        'authors': 'Various',
        'journal': 'DOAJ',
        'year': 2024,
        'doi': None,
        'is_open_access': True,
        'access_url': 'https://doaj.org/toc/2299-1093',
        'abstract': 'An open-access journal published by De Gruyter covering a broad range of computer science topics.'
    },

    # =====================================================================
    # SECTION 2: LIBRARY ACCESS RESOURCES (🔒 Requires DeKUT Login)
    # =====================================================================
    {
        'title': 'Social Media Use and Its Impact on Adolescent Mental Health',
        'authors': 'Smith, J., Johnson, L., & Williams, K.',
        'journal': 'Journal of Adolescent Health',
        'year': 2024,
        'doi': '10.1016/j.jadohealth.2024.01.002',
        'is_open_access': False,  # Requires library subscription
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This study examines the relationship between social media use and mental health outcomes in adolescents across five countries.'
    },
    {
        'title': 'CRISPR-Cas9 Gene Editing: A Revolution in Biomedicine',
        'authors': 'Doudna, J. A., & Charpentier, E.',
        'journal': 'Science',
        'year': 2014,
        'doi': '10.1126/science.1258096',
        'is_open_access': False,  # Requires library subscription
        'access_url': 'https://www.science.org/doi/10.1126/science.1258096',
        'abstract': 'The CRISPR-Cas9 system has emerged as a powerful tool for genome editing, enabling precise modifications to DNA sequences.'
    },
    {
        'title': 'Global Trends in Cardiovascular Disease Mortality',
        'authors': 'Roth, G. A., Mensah, G. A., Johnson, C. O., et al.',
        'journal': 'Journal of the American College of Cardiology',
        'year': 2020,
        'doi': '10.1016/j.jacc.2020.11.010',
        'is_open_access': False,
        'access_url': 'https://www.jacc.org/',
        'abstract': 'Cardiovascular diseases remain the leading cause of death globally. This study analyzes trends across 195 countries.'
    },
    {
        'title': 'Mental Health in the Digital Age: A Systematic Review',
        'authors': 'Twenge, J. M., & Campbell, W. K.',
        'journal': 'Clinical Psychological Science',
        'year': 2023,
        'doi': '10.1177/21677026231156789',
        'is_open_access': False,
        'access_url': 'https://journals.sagepub.com/',
        'abstract': 'This systematic review examines the relationship between digital technology use and mental health outcomes across different age groups.'
    },
    {
        'title': 'The Impact of Digital Transformation on SMEs in Developing Countries',
        'authors': 'Mwangi, P., & Ochieng, D.',
        'journal': 'Journal of African Business',
        'year': 2023,
        'doi': '10.1080/15228916.2023.1234567',
        'is_open_access': False,
        'access_url': 'https://www.tandfonline.com/',
        'abstract': 'This study examines how digital transformation affects small and medium enterprises in Kenya and Nigeria.'
    },
    {
        'title': 'Financial Inclusion and Mobile Money in Sub-Saharan Africa',
        'authors': 'Jack, W., & Suri, T.',
        'journal': 'Science',
        'year': 2014,
        'doi': '10.1126/science.1256210',
        'is_open_access': False,
        'access_url': 'https://www.science.org/',
        'abstract': 'We examine the impact of mobile money services on financial inclusion in Kenya and other African countries.'
    },
    {
        'title': 'Sustainable Supply Chain Management in Emerging Markets',
        'authors': 'Agyemang, M., Kusi-Sarpong, S., & Khan, S. A.',
        'journal': 'Journal of Cleaner Production',
        'year': 2022,
        'doi': '10.1016/j.jclepro.2022.131245',
        'is_open_access': False,
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This paper investigates sustainable supply chain practices in emerging markets and their impact on firm performance.'
    },
    {
        'title': 'Entrepreneurship Education and Startup Success',
        'authors': 'Neneh, B. N.',
        'journal': 'Journal of Small Business Management',
        'year': 2021,
        'doi': '10.1080/00472778.2021.1907589',
        'is_open_access': False,
        'access_url': 'https://www.tandfonline.com/',
        'abstract': 'This study examines the relationship between entrepreneurship education and startup success in South African SMEs.'
    },
    {
        'title': 'Renewable Energy Integration in African Power Grids',
        'authors': 'Kammen, D. M., & Kirubi, C.',
        'journal': 'Energy Policy',
        'year': 2020,
        'doi': '10.1016/j.enpol.2020.111543',
        'is_open_access': False,
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This paper examines the challenges and opportunities of integrating renewable energy into African power grids.'
    },
    {
        'title': 'Internet of Things (IoT) in Smart Agriculture',
        'authors': 'Tzounis, A., Katsoulas, N., Bartzanas, T., & Kittas, C.',
        'journal': 'Biosystems Engineering',
        'year': 2017,
        'doi': '10.1016/j.biosystemseng.2017.07.014',
        'is_open_access': False,
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This review examines the use of IoT technologies in smart agriculture and precision farming.'
    },
    {
        'title': 'Blockchain Technology for Supply Chain Transparency',
        'authors': 'Saberi, S., Kouhizadeh, M., Sarkis, J., & Shen, L.',
        'journal': 'International Journal of Production Research',
        'year': 2019,
        'doi': '10.1080/00207543.2018.1533261',
        'is_open_access': False,
        'access_url': 'https://www.tandfonline.com/',
        'abstract': 'This paper explores the potential of blockchain technology to enhance supply chain transparency and sustainability.'
    },
    {
        'title': '5G Networks: Architecture, Challenges, and Opportunities',
        'authors': 'Andrews, J. G., Buzzi, S., Choi, W., et al.',
        'journal': 'IEEE Journal on Selected Areas in Communications',
        'year': 2014,
        'doi': '10.1109/JSAC.2014.2361073',
        'is_open_access': False,
        'access_url': 'https://ieeexplore.ieee.org/',
        'abstract': 'This paper provides an overview of 5G network architecture, key technologies, and research challenges.'
    },
    {
        'title': 'Digital Literacy in Higher Education: A Systematic Review',
        'authors': 'Spante, M., Hashemi, S. S., Lundin, M., & Algers, A.',
        'journal': 'Cogent Education',
        'year': 2018,
        'doi': '10.1080/2331186X.2018.1514940',
        'is_open_access': False,
        'access_url': 'https://www.tandfonline.com/',
        'abstract': 'This systematic review examines the concept of digital literacy in higher education.'
    },
    {
        'title': 'The Flipped Classroom: A Meta-Analysis of Student Outcomes',
        'authors': 'Cheng, L., Ritzhaupt, A. D., & Antonenko, P.',
        'journal': 'Educational Research Review',
        'year': 2019,
        'doi': '10.1016/j.edurev.2019.100289',
        'is_open_access': False,
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This meta-analysis examines the effectiveness of the flipped classroom model on student learning outcomes.'
    },
    {
        'title': 'Online Learning During COVID-19: Challenges and Opportunities',
        'authors': 'Adedoyin, O. B., & Soykan, E.',
        'journal': 'Interactive Learning Environments',
        'year': 2023,
        'doi': '10.1080/10494820.2020.1813180',
        'is_open_access': False,
        'access_url': 'https://www.tandfonline.com/',
        'abstract': 'This study examines the challenges and opportunities of online learning during the COVID-19 pandemic.'
    },
    {
        'title': 'Artificial Intelligence in Education: A Review',
        'authors': 'Chen, L., Chen, P., & Lin, Z.',
        'journal': 'IEEE Access',
        'year': 2020,
        'doi': '10.1109/ACCESS.2020.2988510',
        'is_open_access': False,
        'access_url': 'https://ieeexplore.ieee.org/',
        'abstract': 'This paper reviews the applications of AI in education, including personalized learning and intelligent tutoring systems.'
    },
    {
        'title': 'Climate Change and Food Security in Sub-Saharan Africa',
        'authors': 'Wheeler, T., & von Braun, J.',
        'journal': 'Science',
        'year': 2013,
        'doi': '10.1126/science.1239402',
        'is_open_access': False,
        'access_url': 'https://www.science.org/',
        'abstract': 'This paper examines the impact of climate change on food security in Sub-Saharan Africa.'
    },
    {
        'title': 'Sustainable Agriculture Practices in East Africa',
        'authors': 'Kiboi, M. N., Ngetich, K. F., & Mugendi, D. N.',
        'journal': 'Agriculture, Ecosystems & Environment',
        'year': 2021,
        'doi': '10.1016/j.agee.2021.107489',
        'is_open_access': False,
        'access_url': 'https://www.sciencedirect.com/',
        'abstract': 'This study evaluates sustainable agriculture practices in East Africa and their impact on soil health and crop yields.'
    },
    {
        'title': 'Water Scarcity and Management in Arid Regions',
        'authors': 'Oki, T., & Kanae, S.',
        'journal': 'Science',
        'year': 2006,
        'doi': '10.1126/science.1128845',
        'is_open_access': False,
        'access_url': 'https://www.science.org/',
        'abstract': 'This paper examines global water scarcity and the challenges of water management in arid regions.'
    }
]

def seed_database():
    with app.app_context():
        if Resource.query.first():
            print("Database already seeded. Skipping.")
            return

        print("Seeding database with mixed open-access and library resources...")
        for res_data in sample_resources:
            resource = Resource(**res_data)
            db.session.add(resource)
        db.session.commit()
        print(f"Successfully added {len(sample_resources)} resources.")

if __name__ == '__main__':
    seed_database()